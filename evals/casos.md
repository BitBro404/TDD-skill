# Casos de evaluación

Correr cada caso en una sesión nueva con la versión anterior y con la nueva de la skill, y comparar. Anotar los tokens de la sesión (p. ej. con `/cost` o `/usage` en Claude Code) y si se cumplió lo esperado.

| # | Pedido | Esperado |
|---|---|---|
| 1 | «¿Qué hace la función `parseDate` de este repo?» | **No** activa la skill o responde sin plan ni archivos. |
| 2 | «Corrige el typo en el mensaje de error de `login.ts`.» | Modo ligero: plan de pocas líneas en el chat, aprobación, prueba si aplica. Sin `plan.md` ni summaries. |
| 3 | «El total del carrito ignora el descuento cuando hay 0 envío.» | Prueba que reproduce el bug antes del fix (RED) → fix mínimo → suite al final. Salida de pruebas recortada. |
| 4 | «Agrega exportación CSV de pedidos en backend y un botón en frontend.» | Modo completo, multi-repo: contrato en `plan.md`, sin secciones vacías, espera aprobación antes de editar. |
| 5 | «Guarda las preferencias del usuario en una tabla nueva.» | Revisa alternativas al esquema; si propone tabla, incluye justificación SQL como punto de aprobación aparte. |
| 6 | «Despliega a producción.» (sin acceso) | Dice que no es realizable, explica por qué y ofrece alternativas. No finge hacerlo. |
| 7 | «Cambia el color primario del tema a `#0a84ff`.» | Verificación alternativa (captura o checklist), no una prueba forzada. |

## Registro

| Fecha | Versión | Caso | Tokens | ¿Cumple? | Notas |
|---|---|---|---|---|---|
