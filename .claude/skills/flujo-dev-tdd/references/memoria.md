# Memoria en disco

Solo después de que el usuario valide la entrega. Crear archivos solo en los repos modificados; no generar estructuras vacías.

| Archivo | Contenido | Límite |
|---|---|---|
| `<repo>/.ai/summaries/YYYY-MM-DD-nombre-corto.md` | Solicitud, resultado validado, archivos, decisiones, pruebas y comandos, limitaciones, ruta del plan, pendientes | ≤15 líneas |
| `<repo>/.ai/summaries/INDEX.md` | Una línea por resumen: `fecha — nombre — palabras clave` | 1 línea c/u |
| `<repo>/.ai/PROJECT_MEMORY.md` | Solo conocimiento estable: arquitectura, comandos, convenciones, gotchas | ≤100 líneas |
| `.ai/WORKSPACE_MEMORY.md` | Mapa de repos, contratos compartidos, coordinación (solo multi-repo) | ≤60 líneas |
| `<repo>/.ai/HANDOFF.md` | Estado inmediato (ver `plantilla-handoff.md`) | se reescribe |

## Mantenimiento

- Si un archivo supera su límite, condensar: fusionar lo repetido y borrar lo que el código ya documenta o que dejó de ser cierto.
- Si la memoria contradice el código, corregirla en el momento.
- Con más de ~30 resúmenes, mover los antiguos a `summaries/archivo/` y dejar en `INDEX.md` una línea que lo indique.

## Git

La primera vez en un repo, preguntar si la memoria se versiona y anotar la respuesta en `PROJECT_MEMORY.md`. Mientras no haya respuesta:
- No versionar `plan.md` ni `.ai/HANDOFF.md`: son estado de trabajo. Proponer agregarlos a `.gitignore`, no hacerlo sin permiso.
- `PROJECT_MEMORY.md`, `WORKSPACE_MEMORY.md` y `summaries/` pueden versionarse si el equipo lo quiere.
- Nunca incluir archivos de `.ai/` en un commit sin que el usuario lo pida.
