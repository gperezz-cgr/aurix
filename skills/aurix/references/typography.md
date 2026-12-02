# Tipografía

Comando: `/aurix tipografia` (typeset). La tipografía es la mitad del diseño: si solo puedes cambiar una cosa, cambia esta.

## Elección
- Elige desde el sujeto: vernáculo del mundo (señalética, etiquetas, editorial, código), idioma y tono. Busca con `scripts/aurix.py search "<sujeto>" -d font`.
- Máximo dos familias, claramente distintas (serif de contraste + grotesca; grotesca + mono para datos reales). Una sola familia con buen rango de pesos suele bastar en Operar.
- Display de un solo uso para el gesto; nunca para cuerpo.
- Evita por inercia las familias saturadas (lista en `anti-slop.md`). Con marca o idioma que lo exija, adelante.
- Comprueba soporte de idioma (acentos, ñ, cirílico, CJK, árabe/hebreo con RTL) antes de enamorarte.

## Escala
| Modo | Ratio | Notas |
|---|---|---|
| Operar | 1.125–1.2 | Escala fija en rem, no fluida; display ≤ 3rem |
| Leer | 1.2–1.25 | Ritmo vertical; titulares moderados |
| Persuadir | 1.25–1.333 | `clamp()` fluido para display |
| Vivir | 1.333–1.5 | Display expresivo, tope ~6rem |

- Cuerpo mínimo 16px en web (1rem); 14px solo en roles densos (tablas, metadatos). Nada bajo 12px.
- Display máximo ~6rem (96px); por encima la línea se rompe en móvil.
- Pasos pequeños (xs/sm) no siguen ratios grandes: fíjalos en 12/14px.

## Medida, interlineado y espaciado
- Prosa: 45–75 caracteres por línea (ideal 65ch). Tablas pueden pasar de 120ch.
- Interlineado del cuerpo 1.5–1.7; más ancho de línea → más interlineado. Serif de texto ≈ +0.05.
- Titulares 1.05–1.2; display grande puede bajar a 0.95–1.0.
- Texto claro sobre oscuro: un poco más de interlineado, un poco más de tracking (+0.01em) y un paso más de peso.
- Tracking negativo moderado en display (hasta −0.04em), positivo solo en versalitas o tamaños pequeños.
- Separación de párrafos: espacio **o** sangría de primera línea, no ambos.
- Más espacio sobre un encabezado que debajo (el encabezado pertenece a lo que sigue).

## Pesos y jerarquía
- Máximo 3 pesos por interfaz (p. ej. 400 / 500–600 / 700).
- Jerarquía con tamaño + peso + espacio; el color es el último recurso.
- Nunca resaltar una palabra del titular en otro color "porque sí" (ver anti-slop).
- Pesos 100–200 solo en display grande.

## Saltos de línea y detalles
- `text-wrap: balance` en titulares y bloques cortos centrados; `text-wrap: pretty` en párrafos.
- Saltos manuales solo entre frases, verificados en todos los anchos.
- `font-variant-numeric: tabular-nums` en tablas, precios, contadores y tiempos.
- `hanging-punctuation` y comillas tipográficas (« » o “ ”) donde se soporte.
- Alineación óptica de iconos con texto: `text-box: trim-both cap alphabetic` en la etiqueta (con fallback).
- Subrayados: `text-underline-offset: 0.2em`, `text-decoration-thickness` coherente.
- Mayúsculas sostenidas solo en etiquetas muy cortas y con tracking +0.04–0.08em; nunca en párrafos.

## Carga
- Solo los archivos y pesos usados; subset por `unicode-range`; `font-display: swap` (u `optional` para texto no crítico).
- `preconnect` a la fuente; precarga solo la fuente del titular.
- Fallback con métricas ajustadas (`size-adjust`, `ascent-override`) para evitar saltos de layout.
- Next.js: `next/font`; self-host cuando sea posible.

## Verificación
- Lee el párrafo a 375px y a 1440px: ¿la medida está en rango?
- `slop_scan.py --scope type` y revisa `overused-font`, `saturated-font`, `tiny-text`, `thin-body`.
- Revisa titulares en todos los anchos: sin viudas de una palabra ni cortes raros.
