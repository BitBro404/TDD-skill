# Workspaces con varios repositorios

## Detección

Buscar repos sin recorrer carpetas pesadas y con profundidad limitada:

```bash
find . -maxdepth 4 \( -name node_modules -o -name vendor -o -name .venv -o -name dist -o -name build -o -name target \) -prune -o -name .git -print
```

Por cada repo en el posible alcance, registrar ruta, rama, `git status --short --branch`, stack, comandos de test/lint/build e instrucciones del proyecto. No modificar Git durante la inspección. Preguntar si no está claro qué repos participan.

## Alcance

- **Un repo:** trabajar solo en ese.
- **Multi-repo:** solo los repos necesarios. No asumir que frontend y backend cambian juntos.
- **Transversal sin cambios de código:** documentar y verificar.
- Si solo se abrió un repo, trabajar dentro de él y no asumir acceso a sus hermanos.

En tareas que cruzan frontend y backend, fijar los contratos (API, payloads, validaciones, autenticación, estados) en `plan.md` antes de implementar y verificar ambos lados, con pruebas de contrato o integración si el proyecto lo permite.

## Estructura

```text
workspace/
├── plan.md                       # plan coordinador
├── .ai/WORKSPACE_MEMORY.md
├── frontend/
│   ├── plan.md                   # solo si tiene pasos propios
│   └── .ai/{PROJECT_MEMORY.md, HANDOFF.md, summaries/INDEX.md}
└── backend/
    └── .ai/…
```
