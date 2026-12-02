# Piso de oficio

El mínimo que toda interfaz cumple antes de entregarse, sin importar la dirección estética. Son condiciones de calidad, no gustos: una dirección brutalista y una minimalista cumplen ambas este piso.

## Índice
1. Tipografía · 2. Color · 3. Espacio y layout · 4. Profundidad · 5. Movimiento · 6. Interacción y estados · 7. Responsive · 8. Accesibilidad · 9. Copy · 10. Detalles de navegador · 11. Rendimiento

---

## 1. Tipografía
- Máximo dos familias; si son dos, que contrasten claramente (serif + sans, grotesca + mono para datos reales).
- Escala modular coherente; no inventes tamaños fuera de ella. Display rara vez por encima de ~6rem.
- Medida de texto corrido entre 60 y 75 caracteres (`max-width: 65ch`).
- Interlineado: cuerpo 1.5–1.7 (algo más en serif), titulares 1.05–1.2.
- Tracking: positivo solo en versalitas o tamaños pequeños; negativo moderado en display (no más allá de −0.04em).
- `font-variant-numeric: tabular-nums` en tablas, precios, contadores y métricas.
- `text-wrap: balance` en titulares, `text-wrap: pretty` en párrafos.
- Carga de fuentes: `font-display: swap`, subset, preconnect; fallback con métricas parecidas (`size-adjust`) para evitar saltos de layout.
- La jerarquía se construye con tamaño, peso y espacio — no con cinco colores distintos.

## 2. Color
- Contraste: texto normal ≥ 4.5:1, texto grande (≥ 24px o ≥ 18.66px bold) y componentes de UI ≥ 3:1. Mídelo con `scripts/contrast.py`.
- Neutros teñidos con el matiz de la marca. Gris puro sobre superficie de color se ve sucio; usa el matiz del fondo a menor croma.
- Un acento principal, usado con escasez (≈ 5–10% de la superficie). Si todo es acento, nada lo es.
- Colores de estado (éxito, aviso, error, info) distinguibles también sin color: icono, texto o forma.
- Modo oscuro: no es invertir. Fondos no negros puros, superficies que suben de luminosidad con la elevación, acentos con algo menos de saturación.
- Claro u oscuro se elige por el contexto de uso y el sujeto, no por la categoría ("es dev tool → oscuro").
- Preferir `oklch()` para definir escalas perceptualmente uniformes cuando el soporte del proyecto lo permita.

## 3. Espacio y layout
- Escala base de 4 u 8 px; todo margen y padding sale de ella.
- La proximidad agrupa: más espacio entre grupos que dentro de ellos.
- Alineación decidida (izquierda por defecto para lectura; centrado solo para bloques cortos).
- Grid explícito; romperlo es válido solo como gesto intencional y único.
- Una sola lógica de contenedores: evita tarjetas dentro de tarjetas.
- Cuida la especificidad CSS: no apiles reglas de padding/margin que compiten entre componentes y globales.

## 4. Profundidad
- Una sola lógica de elevación (sombras, bordes o contraste de superficie; no las tres mezcladas al azar).
- Las sombras tienen dirección y se suavizan con la distancia; varias capas suaves > una sombra gris uniforme.
- Halos de color sin desplazamiento son decoración, no profundidad.
- Blur/vidrio solo cuando hay algo que ver detrás y la legibilidad se mantiene.

## 5. Movimiento
- Un momento coreografiado (carga, revelado, transición clave) vale más que efectos dispersos.
- El movimiento responde a una acción del usuario o comunica un cambio de estado; no decora por decorar.
- Entradas con ease-out exponencial (p. ej. `cubic-bezier(0.16, 1, 0.3, 1)`), salidas más rápidas que entradas.
- Duraciones: micro 100–200 ms, transiciones de componente 200–350 ms, coreografías de página ≤ 800 ms.
- Anima `transform` y `opacity`; evita animar `width`, `height`, `top`, `left`. Nunca `transition: all`.
- `@media (prefers-reduced-motion: reduce)`: reemplaza desplazamientos por fundidos o nada.

## 6. Interacción y estados
- Cada elemento interactivo tiene: default, hover (solo con puntero fino), focus-visible, active, disabled, y loading si dispara trabajo asíncrono.
- Cada vista con datos tiene: cargando (skeleton con la forma real), vacío (invita a la acción), error (qué pasó + cómo salir), éxito.
- Cursor `pointer` en lo clicable; feedback inmediato (< 100 ms) al pulsar.
- Botones primarios: uno por vista o sección. Las acciones destructivas piden confirmación o permiten deshacer.
- Formularios: etiqueta visible siempre (el placeholder no es etiqueta), errores en línea junto al campo, foco al primer error o a un resumen, conservar lo que el usuario escribió.
- Modal solo si la tarea exige interrumpir o proteger el foco; si no, inline, drawer o página.

## 7. Responsive
- Diseña mobile-first; prueba al menos 375, 768, 1280 y 1440 px.
- Objetivos táctiles ≥ 44×44 px (iOS 44pt, Android 48dp).
- Nada de scroll horizontal accidental; textos largos (nombres, emails, traducciones +30%) no rompen el layout.
- Usa container queries cuando el componente vive en contextos de distinto ancho.
- Respeta áreas seguras (`env(safe-area-inset-*)`) en móvil.
- Imágenes con `width`/`height` o `aspect-ratio` para evitar CLS; `srcset`/`sizes` y formatos modernos.

## 8. Accesibilidad
- HTML semántico primero (`button`, `a`, `nav`, `main`, `label`); ARIA solo para lo que la semántica no cubre.
- Nunca `outline: none` sin un `:focus-visible` equivalente o mejor.
- Orden de foco = orden visual. Trampas de foco solo en modales, con escape.
- Iconos decorativos `aria-hidden="true"`; iconos-botón con nombre accesible.
- Imágenes de contenido con `alt` significativo; decorativas con `alt=""`.
- No transmitir información solo con color.
- Idioma del documento (`lang`), títulos de página únicos, encabezados en orden.
- Soporte de zoom 200% y de tamaño de texto dinámico en nativo.

## 9. Copy
- Escribe para el usuario final, en voz activa, con mayúscula inicial (no Title Case, no TODO MAYÚSCULAS como etiqueta).
- Nombres de acción consistentes en todo el producto ("Guardar" es "Guardar" en todas partes).
- Botones con verbo + objeto ("Crear proyecto", no "Enviar" ni "OK").
- Errores: qué pasó y cómo solucionarlo, sin culpar ni disculparse en exceso.
- Estados vacíos: qué es este lugar y el primer paso.
- Sin relleno de marketing en interfaces Operar; sin lorem ipsum en entregables — escribe contenido verosímil del sujeto.

## 10. Detalles de navegador
- `::selection` con los colores de la marca; `caret-color`; `accent-color` en controles nativos.
- Scrollbars discretas y coherentes con el tema cuando se ven.
- `color-scheme: light dark` cuando hay ambos temas.
- Favicon, `<title>` y `theme-color` coherentes.
- Subrayados con `text-underline-offset` y grosor coherentes; anillos de foco con el color de la marca.

## 12. Cobertura del brief
Cada requisito del pedido debe encontrarse en segundos en la pantalla entregada. Recorre el brief punto por punto antes de entregar.

## Profundizar
Cada dominio tiene su referencia larga: `typography.md`, `color.md`, `layout.md`, `motion.md`, `interaction.md`, `responsive.md`, `ux-writing.md`. Índice por prioridad: `ux-rules.md`.

## 11. Rendimiento
- Presupuesto: LCP < 2.5 s, INP < 200 ms, CLS < 0.1.
- No cargues una librería de animación para un fundido; CSS primero.
- Lazy-load debajo del pliegue; precarga solo lo crítico (fuente del titular, imagen hero).
- Evita efectos caros en elementos grandes (blur de fondo a pantalla completa, sombras animadas).
