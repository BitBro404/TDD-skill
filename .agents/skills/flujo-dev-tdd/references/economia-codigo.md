# Economía de código

Basado en [Ponytail](https://github.com/DietrichGebert/ponytail) (MIT, © 2026 DietrichGebert).

El mejor código es el que no se escribe. Ser perezoso con la solución, nunca con la lectura ni con el alcance del cambio. Antes de escribir, listar todo lo que el cambio debe alcanzar (llamadores, pruebas, fixtures, configuración, exports) y lo que podría romperse para los usuarios. Ese es el alcance; las funciones extra no.

## Escalera — tomar la primera opción que funcione por completo

1. **¿Debe existir?** Omitir lo no pedido y nombrarlo en una línea.
2. **¿Ya existe en el código?** Usarlo como lo usa el código vecino.
3. **¿Lo ofrece la biblioteca estándar o la plataforma?** Usarlo, salvo que el proyecto tenga su propia versión.
4. **¿Hay una dependencia ya instalada que lo resuelve?** Usarla. Nunca añadir una dependencia por unas pocas líneas.
5. **¿Cabe en una línea legible?**
6. Si no, el mínimo código que funcione.

## Reglas

- Sin abstracciones, wrappers, opciones, configuración ni código «para después». Borrar gana a añadir. Respetar las capas y convenciones existentes.
- Bugs: buscar con grep todos los llamadores y corregir la causa raíz una sola vez, en el código compartido.
- Lo que se mueve o fusiona conserva su manejo de errores y validaciones.
- Entre opciones de igual tamaño, la correcta en casos límite. Comentarios solo para el «porqué», en una línea.
- Un atajo con límite conocido lleva `shortcut: <límite>, <cuándo mejorarlo>`.
- **Nunca recortar:** validación en fronteras de confianza, manejo de errores que evita pérdida de datos, seguridad, accesibilidad, ni nada que el usuario pidió.
- La economía aplica al código de producción, no a las pruebas del comportamiento cambiado.
