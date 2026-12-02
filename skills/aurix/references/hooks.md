# Hook de escaneo automático (opcional)

`scripts/hook_scan.py` ejecuta el escáner sobre cada archivo de UI que el agente (Claude Code o Codex) edite y le devuelve los hallazgos (accesibilidad, slop visual, color, movimiento; severidad aviso o error) como contexto. Nunca bloquea la edición.

**Es una configuración persistente del entorno: instálala solo si el usuario lo pide o lo aprueba.** Ofrécelo una vez, en una línea, cuando el usuario trabaje en UI de forma continuada.

## Instalar en Claude Code
Añade a `~/.claude/settings.json` (global) o a `.claude/settings.local.json` del proyecto, fusionando con lo que ya exista (lee el archivo antes):
```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          { "type": "command", "command": "python \"<RUTA-ABSOLUTA-A>/aurix/scripts/hook_scan.py\"" }
        ]
      }
    ]
  }
}
```
En Windows usa la ruta con barras normales o escapadas. Si `python` no está en el PATH, usa `py -3`.

## Instalar en Codex
Mismo script, mismo formato de salida. Añade a `~/.codex/hooks.json` (en Windows `%USERPROFILE%\.codex\hooks.json`; o `$CODEX_HOME/hooks.json`), fusionando con lo que exista:
```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "apply_patch|Edit|Write",
        "hooks": [
          { "type": "command", "command": "python \"<RUTA-ABSOLUTA-A>/aurix/scripts/hook_scan.py\"", "timeout": 10, "statusMessage": "Aurix revisa la UI" }
        ]
      }
    ]
  }
}
```
El script lee las rutas `*** Add File:` / `*** Update File:` del parche en `tool_input.command` y las resuelve contra el `cwd` del hook. Codex pide revisar y confiar en un hook nuevo antes de ejecutarlo: esa aprobación es del usuario.

## Controlar
- Desactivar temporalmente: variable de entorno `AURIX_HOOK_DISABLED=1`.
- Ignorar reglas del proyecto: `.aurix/ignore` (ver `product-context.md`).
- Ignorar una línea: comentario `aurix-ignore: <regla>`.

## Qué hacer con los hallazgos
Corrige los reales. Si el brief justifica uno (p. ej. sombras duras en un mundo neobrutalista), márcalo con `aurix-ignore` y una razón breve. No acumules ignores sin evidencia; ignorar una regla entera en el proyecto requiere aprobación del usuario.
