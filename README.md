# Flujo Dev TDD — Multi-repositorio

Skill para coordinar análisis, plan aprobado, implementación TDD, memoria y handoff entre agentes y modelos (Claude Code, OpenCode, Codex/ChatGPT).

## Características

- **Dos modos:** *ligero* para cambios pequeños (plan en el chat, sin archivos de memoria) y *completo* para el resto.
- TDD estricto (RED → GREEN → REFACTOR), con verificación alternativa para lo que no se puede probar automáticamente.
- Workspaces con varios repos Git, `plan.md` coordinador, y memoria y handoff por repo con límites de tamaño.
- **Economía de código** (adaptada de [Ponytail](https://github.com/DietrichGebert/ponytail)) y **web moderna** ([Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance)).
- SQL mínimo: sin tablas ni migraciones, salvo justificación aprobada.
- **Bajo consumo de tokens:** el núcleo (`SKILL.md`) es corto; las guías de `references/` se leen solo cuando la tarea las necesita.

## Estructura

```text
.claude/skills/flujo-dev-tdd/       ← fuente; edita solo aquí
├── SKILL.md                        núcleo: reglas, modos y fases
├── references/                     se cargan bajo demanda
│   ├── plantilla-plan.md
│   ├── plantilla-handoff.md
│   ├── memoria.md
│   ├── multi-repo.md
│   ├── economia-codigo.md
│   ├── web-moderno.md
│   └── sql.md
└── examples/                       plan y handoff de ejemplo
.agents/…  .opencode/…              copias generadas con scripts/sync.sh
evals/casos.md                      casos para comparar versiones de la skill
```

## Instalación

Global, para los agentes que estén instalados:

```bash
scripts/install.sh
```

Con enlaces simbólicos, para que `git pull` actualice la skill sin reinstalar:

```bash
scripts/install.sh --link
```

| Agente | Ruta global |
|---|---|
| Claude Code | `~/.claude/skills/flujo-dev-tdd/` |
| OpenCode | `~/.config/opencode/skills/flujo-dev-tdd/` |
| Codex (ChatGPT) | `~/.agents/skills/flujo-dev-tdd/` (en versiones antiguas, `~/.codex/skills/`) |

Para un solo proyecto, copia la carpeta `.claude/`, `.opencode/` o `.agents/` en la raíz del workspace.

## Desarrollo

1. Edita solo `.claude/skills/flujo-dev-tdd/`.
2. Ejecuta `scripts/sync.sh` para actualizar las otras copias. El CI (`scripts/sync.sh --check`) falla si quedan distintas.
3. Repasa `evals/casos.md` y anota el cambio en `CHANGELOG.md` y en `metadata.version` de `SKILL.md`.

## Licencia

Ver [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) para el material de terceros.
