#!/usr/bin/env bash
# Copia la skill fuente (.claude/) a las demás rutas de agentes.
# Uso: scripts/sync.sh          → sincroniza
#      scripts/sync.sh --check  → falla si alguna copia difiere (para CI)
set -euo pipefail
cd "$(dirname "$0")/.."
src=.claude/skills/flujo-dev-tdd
copies=(.agents/skills/flujo-dev-tdd .opencode/skills/flujo-dev-tdd)

if [[ "${1:-}" == "--check" ]]; then
  status=0
  for dst in "${copies[@]}"; do
    diff -r "$src" "$dst" >/dev/null || { echo "Desincronizada: $dst (ejecuta scripts/sync.sh)"; status=1; }
  done
  exit $status
fi

for dst in "${copies[@]}"; do
  rm -rf "$dst"
  mkdir -p "$(dirname "$dst")"
  cp -r "$src" "$dst"
  echo "Sincronizada: $dst"
done
