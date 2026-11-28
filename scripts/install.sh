#!/usr/bin/env bash
# Instala la skill de forma global para los agentes detectados.
# Uso: scripts/install.sh [--link]   (--link crea enlaces simbólicos en vez de copiar)
set -euo pipefail
src="$(cd "$(dirname "$0")/.." && pwd)/.claude/skills/flujo-dev-tdd"
mode="${1:-}"

install_to() {
  local dst="$1/flujo-dev-tdd"
  mkdir -p "$1"
  rm -rf "$dst"
  if [[ "$mode" == "--link" ]]; then ln -s "$src" "$dst"; else cp -r "$src" "$dst"; fi
  echo "Instalada: $dst"
}

found=0
[[ -d "$HOME/.claude" ]]          && { install_to "$HOME/.claude/skills"; found=1; }
[[ -d "$HOME/.config/opencode" ]] && { install_to "$HOME/.config/opencode/skills"; found=1; }
[[ -d "$HOME/.codex" ]]           && { install_to "$HOME/.agents/skills"; found=1; }
[[ $found == 1 ]] || echo "No se detectó Claude Code, OpenCode ni Codex en $HOME."
