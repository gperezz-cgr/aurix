#!/usr/bin/env sh
# Instala la skill Aurix en Claude Code y/o Codex.
#   ./install.sh                  Claude Code y Codex (copia)
#   ./install.sh --target claude  solo Claude Code (o: codex)
#   ./install.sh --link           enlace simbólico al repositorio (para desarrollar)
#   ./install.sh --force          reemplaza una instalación existente
#   ./install.sh --uninstall      desinstala
set -eu

TARGET=all; LINK=0; FORCE=0; UNINSTALL=0
while [ $# -gt 0 ]; do
  case "$1" in
    --target) TARGET="${2:-}"; shift 2 ;;
    --link) LINK=1; shift ;;
    --force) FORCE=1; shift ;;
    --uninstall) UNINSTALL=1; shift ;;
    -h|--help) sed -n '2,7p' "$0"; exit 0 ;;
    *) echo "Opción desconocida: $1" >&2; exit 1 ;;
  esac
done
case "$TARGET" in all|claude|codex) ;; *) echo "--target debe ser all, claude o codex" >&2; exit 1 ;; esac

REPO=$(cd "$(dirname "$0")" && pwd)
SKILL="$REPO/skills/aurix"
AGENT="$REPO/agents/aurix.md"
CLAUDE_HOME="$HOME/.claude"
CODEX_DIR="${CODEX_HOME:-$HOME/.codex}"
[ -f "$SKILL/SKILL.md" ] || { echo "No encuentro skills/aurix/SKILL.md junto a este script." >&2; exit 1; }

remove_install() {
  # Un enlace se borra como enlace: nunca toca el contenido del repositorio.
  if [ -L "$1" ]; then rm -f "$1"; elif [ -e "$1" ]; then rm -rf "$1"; fi
}

install_skill() {
  if [ -e "$1" ] || [ -L "$1" ]; then
    if [ "$FORCE" -ne 1 ]; then echo "  aviso: ya existe $1 — usa --force para reemplazarlo"; return; fi
    remove_install "$1"
  fi
  mkdir -p "$(dirname "$1")"
  if [ "$LINK" -eq 1 ]; then
    ln -s "$SKILL" "$1"; echo "  enlazada  $1 -> $SKILL"
  else
    cp -R "$SKILL" "$1"; find "$1" -name __pycache__ -type d -prune -exec rm -rf {} +; echo "  copiada   $1"
  fi
}

install_agent() {
  if [ -e "$1" ] && [ "$FORCE" -ne 1 ]; then echo "  aviso: ya existe $1 — usa --force para reemplazarlo"; return; fi
  mkdir -p "$(dirname "$1")"; cp "$AGENT" "$1"; echo "  copiado   $1"
}

do_claude() {
  echo "Claude Code:"
  if [ "$UNINSTALL" -eq 1 ]; then
    remove_install "$CLAUDE_HOME/skills/aurix"; remove_install "$CLAUDE_HOME/agents/aurix.md"; echo "  desinstalada"
  else
    install_skill "$CLAUDE_HOME/skills/aurix"; install_agent "$CLAUDE_HOME/agents/aurix.md"
  fi
}

do_codex() {
  echo "Codex:"
  if [ "$UNINSTALL" -eq 1 ]; then remove_install "$CODEX_DIR/skills/aurix"; echo "  desinstalada"
  else install_skill "$CODEX_DIR/skills/aurix"; fi
}

[ "$TARGET" = codex ] || do_claude
[ "$TARGET" = claude ] || do_codex

if [ "$UNINSTALL" -ne 1 ]; then
  command -v python3 >/dev/null 2>&1 || command -v python >/dev/null 2>&1 || echo "  aviso: no encontré Python 3; los scripts de Aurix lo necesitan"
  printf '\nListo. Reinicia el agente y escribe /aurix (Claude Code) o $aurix (Codex).\n'
fi
