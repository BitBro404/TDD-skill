# Flujo Dev TDD — Multi-repositorio

Skill para coordinar análisis, planificación aprobada, implementación TDD, memoria y handoff entre agentes/modelos (Claude Code, OpenCode, Codex/ChatGPT).

## Características

- Workspaces con varios repositorios Git, `plan.md` coordinador y memoria/handoff por repo.
- **Mapa automático del proyecto (estilo [graphify](https://github.com/safishamsi/graphify)):** `scripts/project_map.py` genera `.ai/PROJECT_MAP.md` con el árbol, los símbolos de cada archivo y los archivos más importados. Incremental, respeta `.gitignore`, detecta repos anidados y no necesita dependencias (solo Python 3). Hooks Git opcionales con `--install-hook`.
- TDD estricto (RED → GREEN → REFACTOR) con aprobación explícita del plan.
- **Economía de código (estilo [Ponytail](https://github.com/DietrichGebert/ponytail)):** mínimo código necesario, reutilizar antes de escribir, sin abstracciones especulativas, sin recortar validación, seguridad ni accesibilidad.
- **Desarrollo web moderno ([Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance)):** objetivo Baseline, plataforma nativa primero, mejora progresiva y fallbacks ligeros.
- **SQL mínimo:** evitar tablas y migraciones; si son inevitables, justificación obligatoria en el plan.
- **Tareas no realizables:** explicar el motivo y ofrecer alternativas.
- **Pragmatismo y estoicismo** explícitos en cada plan.

## Rutas incluidas

- `.claude/skills/flujo-dev-tdd/SKILL.md`
- `.agents/skills/flujo-dev-tdd/SKILL.md`
- `.opencode/skills/flujo-dev-tdd/SKILL.md`

Las copias comparten el flujo TDD y la orquestación portable por roles; cada una incluye instrucciones de delegación específicas para Claude Code, OpenCode o Codex.

## Mapa del proyecto

```bash
python3 ~/.claude/skills/flujo-dev-tdd/scripts/project_map.py .            # genera .ai/PROJECT_MAP.md
python3 ~/.claude/skills/flujo-dev-tdd/scripts/project_map.py . --install-hook  # regenera en commit/checkout/merge
```

El agente lo ejecuta solo al empezar y tras implementar; los hooks son opcionales y requieren tu autorización.

## Instalación global

Copia la carpeta completa `flujo-dev-tdd/` (incluye `scripts/`).

| Agente | Ruta |
|---|---|
| Claude Code | `~/.claude/skills/flujo-dev-tdd/SKILL.md` |
| OpenCode | `~/.config/opencode/skills/flujo-dev-tdd/SKILL.md` |
| Codex (ChatGPT) | `~/.agents/skills/flujo-dev-tdd/SKILL.md` (o `~/.codex/skills/` en versiones antiguas) |

Para un solo proyecto, copia las carpetas `.claude/`, `.opencode/` o `.agents/` en la raíz del workspace.

## Orquestación entre modelos

La guía asigna trabajo por capacidad: lector económico para ubicar contexto, planificador de mayor capacidad solo para tareas complejas e implementador equilibrado para TDD. Adapta esos roles a los modelos y mecanismos de delegación disponibles en cada proveedor; no asumas nombres ni selección de modelo por subagente. Consulta las secciones de cada agente en las rutas de instalación anteriores.
