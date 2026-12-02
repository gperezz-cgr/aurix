# Interacción, estados, formularios, navegación y robustez

Comandos: `/aurix endurecer` (harden) y la parte interactiva de cualquier construcción.

## Estados de componente
Todo componente interactivo diseña: default · hover (solo `@media (hover: hover)`) · focus-visible · active/pressed · disabled · loading · error · seleccionado (si aplica).
- Foco: anillo de 2–3px con ≥ 3:1 contra el fondo y `outline-offset: 2px`; nunca quitarlo sin reemplazo.
- Disabled: opacidad 0.38–0.5 **y** cursor/semántica; explica por qué está deshabilitado si no es obvio.
- Loading en botones: conserva el ancho, muestra progreso, evita doble envío.
- Feedback visible en < 100 ms tras cada acción.

## Estados de vista
Cargando (skeleton con la forma real si tarda > 300 ms; spinner solo en acciones cortas) · vacío · sin resultados · filtrado sin coincidencias · sin permisos · error · éxito · offline.
Los estados vacíos distinguen: primer uso, vaciado por el usuario, sin resultados, sin permisos, error — cada uno con su mensaje y su siguiente paso.

## Formularios
- Etiqueta visible y persistente siempre; el placeholder es solo un ejemplo.
- `type` e `inputmode` correctos (email, tel, number, url) y `autocomplete` (name, email, street-address, one-time-code…).
- Validación al salir del campo (blur), no mientras se escribe; el error desaparece al corregirlo.
- Error junto al campo, con `aria-invalid` y `aria-describedby`; al enviar con errores, foco al primer error o a un resumen enlazado.
- Conserva lo escrito tras un error; permite pegar; acepta formatos flexibles (espacios en teléfonos, mayúsculas en correos).
- El botón de envío no empieza deshabilitado: deja intentar y explica qué falta.
- Marca lo opcional (o lo obligatorio, de forma consistente).
- Formularios largos: agrupa con `fieldset/legend`, pasos con progreso, guardado automático y aviso de cambios sin guardar.
- Altura de campos ≥ 44px; 16px de texto en móvil (evita el zoom automático de iOS).
- Con IME (chino, japonés, coreano), no envíes con Enter durante la composición (`isComposing`).

## Acciones destructivas
Nombra el objeto y la consecuencia ("Eliminar 3 facturas"). Prefiere **deshacer** (toast con acción, 5–10 s) a un diálogo de confirmación; confirma solo lo irreversible, y separa visualmente la acción destructiva.

## Diálogos y overlays
- Modal solo si la tarea necesita interrumpir o proteger el foco; si no, inline, drawer o página.
- `<dialog>` nativo o equivalente: foco dentro al abrir, trampa de foco, Escape cierra, foco vuelve al disparador, fondo inerte.
- Hojas y drawers en móvil con gesto de cierre **y** botón visible.

## Navegación
- Indicador de ubicación activa (no solo color).
- Móvil: barra inferior para 3–5 destinos principales; drawer para lo secundario. Escritorio ≥ 1024px: barra lateral o superior.
- Breadcrumbs cuando hay ≥ 3 niveles.
- Atrás funciona y preserva el estado (scroll, filtros). URLs enlazables para vistas y filtros.
- En apps de una sola página, mueve el foco y anuncia el cambio de ruta.
- Búsqueda accesible con teclado (`/` o `Ctrl+K` si hay atajos) y visible donde se espera.

## Notificaciones
Toasts con `aria-live="polite"`, 4–6 s o persistentes si contienen una acción; no tapes controles críticos; los errores importantes no son toasts efímeros.

## Robustez (`endurecer`)
Para la prueba visual sistemática con datos del peor caso (interruptor demo/peor caso, `aurix.py stress`), usa `stress.md`. Prueba y diseña para:
- Textos extremos: nombres de 60+ caracteres, palabras sin espacios, emoji, URLs largas → `min-width: 0` en hijos flex/grid, `overflow-wrap: anywhere`, truncado con tooltip o `line-clamp`.
- Volumen: 0, 1, 3, 1 000+ ítems (virtualiza listas > ~50–100 ítems complejos).
- Números grandes, negativos, monedas y fechas con `Intl.NumberFormat` / `Intl.DateTimeFormat`.
- i18n: +30–40 % de longitud (alemán), propiedades lógicas (`margin-inline-start`) para RTL, frases completas traducibles con variables.
- Red: 3G lenta, timeout, offline, reintento; cancela peticiones al desmontar.
- Errores HTTP: 400 (qué corregir), 401 (iniciar sesión), 403 (sin permiso y a quién pedirlo), 404 (qué buscar), 429 (esperar), 500 (reintentar + soporte).
- Doble clic en enviar, refrescar a mitad de flujo, sesión expirada, pestaña en segundo plano.
- Interacciones optimistas con reversión si falla.
- Gestos personalizados (sliders, arrastre): alternativa de teclado y de un solo toque; un segundo dedo no secuestra el arrastre; `pointercancel`, `lostpointercapture` y `blur` limpian el estado; el scroll de la página sigue funcionando sobre el control.
- Tiempos útiles: debounce de búsqueda 250–300 ms, throttle de scroll/resize ~100 ms.
