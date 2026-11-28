# Desarrollo web moderno

Basado en [Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance). Aplica a HTML, CSS, JavaScript de navegador, UI, rendimiento, accesibilidad, PWA y seguridad web.

- **Baseline:** usar el objetivo del proyecto (buscarlo en `AGENTS.md`/`CLAUDE.md`). Si no hay, asumir *Widely available* (≥30 meses interoperable). *Newly available*: interoperable hace menos de 30 meses; *Limited*: no interoperable. Anotar en el plan el objetivo usado.
- **Plataforma primero:** preferir lo nativo (`<dialog>`, popover, `<details>`, validación nativa de formularios, container queries, `:has()`, nesting, view transitions…, según el objetivo Baseline) frente a JS o librerías, porque traen accesibilidad y rendimiento. Un componente de la casa gana a un widget nativo.
- **Mejora progresiva:** lo puramente aditivo puede no funcionar en navegadores antiguos; lo crítico lleva un fallback.
- **Fallbacks ligeros:** propios de menos de ~50 líneas o polyfills cargados condicionalmente, en vez de bundles pesados.
- **Calidad:** Core Web Vitals, accesibilidad (semántica, foco, teclado, contraste), seguridad (CSP, sanitización, cookies) y privacidad.
- Anotar los gotchas de la plataforma (cuotas, diferencias entre motores) en `PROJECT_MEMORY.md`.
- **CLI opcional:** si `modern-web-guidance` está instalado, usar `modern-web-guidance search "<consulta>"`, `retrieve <id>` o `legacy-scan .`. No instalarlo ni ejecutarlo con `npx` sin autorización. Las guías de origin trials o características volátiles, solo con aprobación explícita.
