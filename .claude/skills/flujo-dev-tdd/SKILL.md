---
name: flujo-dev-tdd
description: Úsala cuando el usuario pida implementar, corregir, refactorizar o ampliar código (uno o varios repositorios Git). Guía análisis, plan aprobado, TDD (RED→GREEN→REFACTOR), mínimo código, memoria en disco y handoff entre agentes. No la uses para preguntas, explicaciones o revisiones sin cambios.
metadata:
  version: "2.0.0"
---

# Flujo Dev TDD

Las rutas `references/…` y `examples/…` son relativas a la carpeta de esta skill. Léelas **solo** cuando el paso lo indique.

## Reglas que nunca se rompen

1. No implementar antes de que el usuario apruebe el plan. Cambiar el plan no autoriza a ejecutarlo.
2. Nunca afirmar que se leyó, ejecutó o pasó algo que no ocurrió. Reportar resultados reales.
3. Sin commit, push, merge, rebase, reset, migraciones contra bases compartidas ni operaciones destructivas sin autorización explícita.
4. Preservar los cambios preexistentes del usuario (`git status` antes de editar).
5. No debilitar pruebas, cobertura, validación, seguridad ni accesibilidad para obtener verde.
6. No ampliar el alcance en silencio. Si algo no es realizable: decirlo, dar el motivo con evidencia y ofrecer alternativas ordenadas, con su costo.

## Elegir modo

- **Pregunta, explicación o «mira esto»:** responder solo lo pedido. Sin plan ni cambios.
- **Ligero:** el cambio toca 1–2 archivos de un repo y no altera contratos, esquema SQL ni dependencias. Plan de 3–5 líneas en el chat → aprobación → TDD → reporte. Sin `plan.md`, sin resumen y sin memoria, salvo que el usuario lo pida.
- **Completo:** todo lo demás. Fases 1–6.

Ante la duda, proponer el modo en una línea y dejar que el usuario decida. Si en modo ligero el cambio crece, pasar al modo completo y avisar.

## Fase 1 — Contexto (barato primero)

1. Leer `HANDOFF.md` y `summaries/INDEX.md` del repo (y `.ai/WORKSPACE_MEMORY.md` si es multi-repo). Buscar con grep en los resúmenes y leer **como máximo 2** relevantes.
2. Leer las instrucciones del proyecto (`AGENTS.md`, `CLAUDE.md`). Inspeccionar el código con búsquedas y fragmentos, no con archivos enteros; no releer lo ya leído. Si el agente permite subagentes, delegar la exploración amplia y quedarse solo con la conclusión.
3. El código actual manda: si la memoria lo contradice, corregir la memoria.
4. Si hay un plan activo para la misma solicitud, preguntar si se continúa, modifica o descarta.
5. Si el workspace puede tener varios repos, leer `references/multi-repo.md`.

## Fase 2 — Análisis

Reformular objetivo y alcance. Preguntar solo lo que no se pueda resolver inspeccionando y que cambie el alcance, el diseño o los criterios de aceptación. No editar archivos de implementación.

## Fase 3 — Plan en disco

Escribir `plan.md` en la raíz del workspace (o del repo, si se abrió solo uno) con la plantilla de `references/plantilla-plan.md`. Omitir toda sección que no aplique: nada de secciones vacías ni con «N/A». Presentar un resumen breve (alcance, riesgos, verificación) y **esperar aprobación**.

- **Aprobación por adelantado:** si el usuario aprueba el plan *y* su ejecución completa, no volver a pedir permiso por tarea.
- **Ajuste menor:** un detalle dentro del alcance aprobado se anota en el «Registro de decisiones» y no exige nueva aprobación. Una decisión nueva de alcance, contrato o riesgo sí la exige.

## Fase 4 — Ejecución TDD

Por cada cambio de comportamiento:
- **RED:** una prueba que expresa el comportamiento y falla por el motivo correcto. Un bug se corrige solo después de tener una prueba que lo reproduce.
- **GREEN:** el mínimo cambio que la pasa (ver `references/economia-codigo.md` si hay que decidir cómo).
- **REFACTOR:** limpiar sin cambiar el comportamiento y volver a probar.

**Si no es testeable de forma automática** (configuración, CSS visual, documentación, infraestructura, repo sin framework de pruebas): el plan define la verificación alternativa (comando, captura, checklist manual) y se ejecuta igual. No forzar pruebas sin sentido ni introducir un framework sin aprobación.

**Salida de pruebas acotada:** en cada ciclo correr solo la prueba concreta, en modo silencioso o con la salida recortada (`… 2>&1 | tail -n 40`). La suite completa, lint y build, una vez al final.

Marcar las casillas de `plan.md` a medida que avanza. Ante una contradicción o un riesgo no previsto, detener esa parte y consultar.

Leer según la tarea: `references/web-moderno.md` (HTML/CSS/JS de navegador, UI) · `references/sql.md` (si se plantea tocar el esquema).

## Fase 5 — Entrega

Por repo: cambios, pruebas ejecutadas y su resultado, lint/build, lo no ejecutado y por qué, y pasos de validación para el usuario. Cerrar con 1–2 líneas sobre lo omitido o no verificado y los riesgos. Esperar la validación; si reporta defectos, reabrir el plan y corregir con TDD.

## Fase 6 — Memoria (solo tras la validación del usuario)

Leer `references/memoria.md` y aplicar sus límites: resumen ≤15 líneas, `PROJECT_MEMORY.md` ≤100 líneas, `HANDOFF.md` se reescribe (no crece).

## Sesiones largas

Al terminar cada tarea aprobada (o cada 3 tareas de un plan largo): actualizar `HANDOFF.md` con `references/plantilla-handoff.md` y sugerir al usuario compactar o limpiar el contexto. Nunca borrar memoria ni planes para «limpiar».
