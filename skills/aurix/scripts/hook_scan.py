#!/usr/bin/env python3
"""Hook PostToolUse opcional (Claude Code y Codex): escanea los archivos de UI recién editados con slop_scan.

Lee el JSON del hook por stdin. Toma tool_input.file_path (Edit/Write de Claude Code) o las rutas
"*** Add File:" / "*** Update File:" de un parche (apply_patch de Codex) y, por cada archivo de UI, ejecuta las reglas
"inmediatas" (accesibilidad + slop visual) y devuelve los hallazgos como contexto para el agente.
Nunca bloquea la edición. Desactívalo con la variable de entorno AURIX_HOOK_DISABLED=1.

Instalación (la decide el usuario): ver references/hooks.md.
"""
import io
import json
import os
import re
import sys
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCH = re.compile(r"^\*\*\* (?:Add|Update) File: (.+?)\s*$", re.M)
UI = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}


def edited_paths(payload):
    """Rutas de UI existentes que tocó la herramienta, relativas al cwd del hook si no son absolutas."""
    ti = payload.get("tool_input") or {}
    if isinstance(ti, str):
        ti = {"input": ti}
    found = [ti.get("file_path") or ti.get("path") or ""]
    stack = list(ti.values())
    while stack:  # el parche puede llegar como string o dentro de una lista (command)
        v = stack.pop()
        if isinstance(v, str):
            found += PATCH.findall(v)
        elif isinstance(v, (list, dict)):
            stack.extend(v.values() if isinstance(v, dict) else v)
    base = payload.get("cwd") or os.getcwd()
    out = []
    for p in found:
        p = p.strip()
        if not p:
            continue
        p = p if os.path.isabs(p) else os.path.join(base, p)
        if os.path.splitext(p)[1].lower() in UI and os.path.isfile(p) and p not in out:
            out.append(p)
    return out


def main():
    if os.environ.get("AURIX_HOOK_DISABLED") == "1":
        return 0
    try:
        payload = json.load(sys.stdin)
    except ValueError:
        return 0
    paths = edited_paths(payload)
    if not paths:
        return 0
    import slop_scan
    lines = []
    for path in paths:
        buf = io.StringIO()
        with redirect_stdout(buf):
            slop_scan.main([path, "--json", "--scope", "a11y,slop,color,motion", "--min-severity", "warn"])
        try:
            found = json.loads(buf.getvalue()).get("findings", [])
        except ValueError:
            continue
        found = [f for f in found if f["file"] != "(global)"]
        if not found:
            continue
        lines.append(f"Aurix · {len(found)} hallazgo(s) en {os.path.basename(path)}:")
        for f in found[:12]:
            lines.append(f"- [{f['severity']}] {f['rule']} línea {f['line']}: {f['message']} → {f['fix']}")
    if not lines:
        return 0
    lines.append("Corrige los reales; si el brief justifica uno, márcalo con `aurix-ignore: <regla>`.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": "\n".join(lines)}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
