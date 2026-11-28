# Plan: Bloquear login tras 5 intentos fallidos

## Objetivo y resultado esperado
Tras 5 intentos fallidos en 15 min, `POST /login` responde `429` con `{"error":"too_many_attempts","retry_after":<seg>}`.

## Alcance
- Repos incluidos: `backend/`. Excluidos: `frontend/` (ya muestra el mensaje de cualquier 4xx).
- Se omite deliberadamente: desbloqueo manual por admin, notificación por correo.

## Criterios de aceptación
- El 6.º intento dentro de la ventana devuelve 429; uno correcto antes de llegar al límite reinicia el contador.
- Pasada la ventana, se vuelve a aceptar el login.

## Tareas
- [ ] Contador de intentos por usuario
  - Repo / archivos: `backend/src/auth/login.ts`, `backend/test/auth/login.test.ts`
  - RED: test «6.º intento fallido → 429» falla con 401.
  - GREEN: reutilizar `RateLimiter` de `src/lib/rate-limit.ts` (ya usado en `/signup`).
- [ ] Reinicio tras un login correcto
  - RED: test «4 fallos + éxito + 1 fallo → 401».
  - Depende de: tarea anterior.

## Riesgos y mitigación
| Riesgo | Bajo nuestro control | Mitigación |
|---|---|---|
| `RateLimiter` en memoria no se comparte entre réplicas | No (infra) | Aceptado para v1; `shortcut:` anotado; Redis si hay >1 réplica |

## Reutilización
- `RateLimiter` existente; sin tabla nueva ni dependencia nueva.

## Comandos de verificación
`npm test -- auth/login` · al final `npm test && npm run lint`

## Estado y siguiente paso
Pendiente de aprobación.
