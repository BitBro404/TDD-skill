# Persistencia y SQL

Evitar crear tablas o migraciones. Antes de proponer una, agotar alternativas: tablas o columnas existentes, columnas JSON/JSONB ya presentes, datos derivados en consultas o vistas, configuración, caché, almacenamiento ya disponible o lógica en la aplicación.

Si es inevitable, el plan incluye «Justificación de cambio de esquema SQL» con:
- por qué es imprescindible;
- alternativas descartadas y el motivo de cada descarte;
- impacto: datos existentes, bloqueos, tamaño, índices;
- rollback y cómo se prueba la migración.

Es un punto de aprobación explícito y separado. Nunca ejecutar migraciones contra bases compartidas o de producción sin autorización.
