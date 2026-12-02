# Estresar la interfaz

Comando: `/aurix estresar` (break, stress). Antes de publicar, rompe la UI con los peores datos realistas. Los diseños se hacen con "Ana García" y "$1.200"; producción trae "María de los Ángeles Fernández-Villaseñor", cero resultados y montos de nueve cifras.

## 1. Mapa de campos
Lista cada dato dinámico de la superficie y su rango real: nombre, correo, título, descripción, número, precio, fecha, URL, etiquetas, avatar, contadores, listas. Para cada uno: ¿qué pasa si viene **largo, corto, vacío, enorme, en otro alfabeto o mal formado**?

## 2. Datos del peor caso
`python "<aurix>/scripts/aurix.py" stress [--fields name,email,price…] [--json]` devuelve un conjunto listo por tipo de campo:
- textos larguísimos sin espacios y con espacios, de una sola letra, vacíos y solo espacios;
- nombres compuestos, con apóstrofo, guion, tildes, CJK, árabe (RTL) y emoji;
- correos y URLs extremas;
- números: 0, negativos, decimales largos, millones, mil millones;
- fechas: hoy, hace años, futuro lejano, zonas horarias límite;
- listas: 0, 1, 2 y 1000 elementos.

## 3. Interruptor de prueba
Con servidor de desarrollo, añade un interruptor temporal **"Datos demo / Peor caso"** (marcado `data-aurix-stress`) que reemplace los datos de la vista. Captura ambos estados a 375 y 1280 px. Al terminar, elimínalo y verifica con `grep -r "data-aurix-stress"` que no queda nada.

## 4. Correcciones típicas
| Rotura | Corrección |
|---|---|
| Un hijo flex desborda y empuja todo | `min-width: 0` en el hijo (y `overflow: hidden` si aplica) |
| Una palabra larga o URL rompe el ancho | `overflow-wrap: anywhere` (o `break-word`) |
| Título de una línea que no cabe | `text-overflow: ellipsis` + texto completo accesible (`title` o tooltip) |
| Descripción multilínea sin control | `line-clamp: N` con "ver más" si el contenido importa |
| Columnas de cifras que bailan | `font-variant-numeric: tabular-nums`, alineación a la derecha |
| "1 resultados", "0 elemento" | `Intl.PluralRules` o la función de plural del i18n del repo |
| Montos y fechas con formato fijo | `Intl.NumberFormat` (moneda, compacto: "1,2 M") y `Intl.DateTimeFormat` / tiempo relativo |
| Lista vacía en blanco | estado vacío con explicación y acción siguiente |
| Avatar sin imagen | iniciales o figura neutra con el mismo tamaño |
| RTL descolocado | propiedades lógicas (`margin-inline-start`, `inset-inline`), `dir="auto"` en texto de usuario |
| Emoji o CJK cortados o desalineados | `line-height` suficiente, fuentes con respaldo del sistema |
| Botón que crece con la traducción | ancho mínimo, no fijo; prueba +40 % de longitud (alemán) |
| Tabla que revienta con 1000 filas | paginación o virtualización |

## 5. Informe
Por cada elemento roto: **elemento · dato que lo rompe · causa · corrección aplicada · captura antes/después**. Lo que no se pudo probar (datos que solo vienen del backend real, por ejemplo), dilo.

## Verificación
Capturas con peor caso a 375, 768 y 1280 px; zoom 200 %; sin scroll horizontal; ningún texto cortado sin forma de leerlo completo.
