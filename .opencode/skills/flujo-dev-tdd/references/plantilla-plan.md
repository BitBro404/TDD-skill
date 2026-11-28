# Plantilla de plan.md

Incluir solo las secciones que aporten algo a esta tarea. Las marcadas con *(siempre)* son obligatorias. Separar hechos confirmados, suposiciones y pendientes. Las tareas deben poder ejecutarse sin el historial del chat. Ejemplo corto: `../examples/plan-ejemplo.md`.

```markdown
# Plan: <tarea>

## Objetivo y resultado esperado            (siempre)
## Alcance                                   (siempre)
- Repos incluidos / excluidos:
- Se omite deliberadamente:
## Decisiones confirmadas
## Contratos entre repos                     (solo multi-repo)
## Criterios de aceptación                   (siempre)
## Tareas                                    (siempre)
- [ ] <tarea concreta y verificable>
  - Repo / archivos:
  - RED (o verificación alternativa si no es testeable):
  - GREEN:
  - Depende de:
## Riesgos y mitigación                      (siempre, aunque sea una línea)
| Riesgo | Bajo nuestro control | Mitigación / respuesta |
## Reutilización                             (si evita escribir código)
- Código existente, plataforma o dependencias ya instaladas que se usan:
## Web moderna                               (solo frontend; ver web-moderno.md)
- Objetivo Baseline / características nativas y fallbacks:
## Justificación de cambio de esquema SQL    (solo si es inevitable; ver sql.md)
## No realizable y alternativas              (si aplica)
## Preguntas abiertas
## Comandos de verificación                  (siempre)
## Estado y siguiente paso                   (siempre)
## Registro de decisiones
```

Sobre los riesgos: separar lo que controlamos (código, pruebas, diseño) de lo que no (APIs externas, entornos, deuda heredada) y anotar qué puede fallar y cómo se responde. Una línea por riesgo; sin texto de relleno.

Un plan secundario por repo (`<repo>/plan.md`) solo cuando ese repo tiene pasos técnicos propios. Enlaza al coordinador con una ruta relativa y no lo duplica.
