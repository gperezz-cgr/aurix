# Datos y gráficos dentro de interfaces

Para gráficos dentro de una UI (dashboards, analítica, informes). Si el entorno tiene la skill `dataviz`, úsala para la implementación detallada del gráfico; esta guía cubre cómo encaja en el diseño.

## Elegir
`python scripts/aurix.py search "<qué quieres mostrar>" -d chart` devuelve el tipo recomendado, alternativas, cuándo no usarlo y la nota de accesibilidad. Reglas rápidas:
- Tiempo → línea. Comparar → barras horizontales ordenadas. Parte del todo → barra apilada al 100 % (pie solo con ≤ 5 partes). Meta → bullet chart (no velocímetros). Distribución → histograma o box plot. Geografía → coropleta **normalizada** (tasas, no conteos).
- Más de ~1 000 puntos: agrega o muestrea.

## Diseño
- El gráfico responde una pregunta: ponla como título ("Las ventas crecieron 18 % desde marzo"), no "Ventas".
- Etiquetado directo antes que leyenda; leyenda visible si hay más de una serie.
- Ejes legibles, líneas de rejilla sutiles, números formateados con `Intl.NumberFormat` y tabulares.
- Color: categórico ≤ 7 tonos distinguibles; secuencial de un matiz; divergente con neutro central. Marcas de datos ≥ 3:1 contra el fondo, etiquetas ≥ 4.5:1. No solo color: patrones, formas o etiquetas.
- Destaca la tendencia o el dato clave; atenúa el resto.
- Estados: cargando (skeleton con la forma del gráfico), sin datos (explica por qué), error.

## Accesibilidad
- Resumen textual del hallazgo y tabla de datos alternativa.
- Tooltips accesibles con teclado; elementos enfocables si son interactivos.
- Tablas ordenables con `aria-sort`.
- Mapas: atribución, alternativa sin arrastre, no solo color, texto de las ventanas emergentes sin HTML interpolado.
- Animación de entrada opcional y desactivada con reduced-motion.

## Evitar
Gráficos decorativos sin datos (sparklines de relleno, anillos de progreso como adorno), 3D, pies con muchas partes, dashboards de vanidad con números gigantes sin contexto.
