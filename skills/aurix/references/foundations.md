# Fundamentos de producto

Comando: `/aurix fundamentos`. Lista de verificación de lanzamiento: lo que una interfaz de otro mundo necesita alrededor para no parecer un prototipo. Marca cada punto como ✓, ✗ o "no verificado" (si requiere red o acceso que no tienes). Los secretos se reportan por archivo y línea, nunca se imprimen.

| Id | Comprobación |
|---|---|
| secretos-fuera-del-repo | Sin claves ni tokens en el código o en archivos versionados |
| contraste-legible | Contraste medido en ambos temas |
| sin-patrones-ia-genericos | `slop_scan.py` sin avisos sin justificar |
| pagina-404 | Página 404 diseñada con salida (buscar, inicio) |
| pagina-error | Página/estado de error general (500) con reintento |
| iconos-app | Favicon (SVG + ICO), apple-touch-icon 180px, manifest con 192/512px |
| previews-sociales | Open Graph / Twitter card 1200×630 con título y descripción reales |
| paginas-legales | Privacidad, términos y cookies si aplica |
| tokens-de-diseno | Los valores salen de tokens documentados (DESIGN.md) |
| reduced-motion | Respetado en todo el sitio |
| meta-basicos | `<title>` único por página, meta description, `lang`, `theme-color` |
| readme-funciona | El README permite levantar el proyecto |
| ci-con-tests | CI ejecuta build y tests |
| paquetes-reales | Dependencias existen y están mantenidas (no paquetes alucinados) |
| escaneo-dependencias | Dependabot/Renovate o equivalente |
| seguimiento-errores | Captura de errores en producción |
| migraciones-reversibles | Cambios de base de datos con vuelta atrás |
| archivos-gigantes | Ningún archivo de código > 1 000 líneas sin justificar |
| dependencias-al-dia | Sin versiones mayores muy atrasadas |
| infraestructura-como-codigo | Despliegue reproducible |
| analitica-respetuosa | Analítica con consentimiento y sin datos personales en URLs |

Entrega: tabla con estado, y los 3 siguientes pasos más valiosos.
