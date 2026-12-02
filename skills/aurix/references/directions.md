# Direcciones, tipografía y paleta

Puntos de partida para la Fase 2. Úsalos para **pensar**, no para copiar: una buena dirección mezcla una familia estética con el vocabulario concreto del sujeto.

## Índice
1. Cómo derivar una dirección del sujeto · 2. Familias estéticas · 3. Emparejamientos tipográficos · 4. Recetas de paleta · 5. Patrones de landing · 6. Calibración por modo

---

## 1. Derivar del sujeto
Responde en una línea cada una:
- **Materiales**: ¿de qué está hecho el mundo del producto? (papel, acero, tela, vidrio, tierra, pantallas)
- **Artefactos**: ¿qué objetos impresos o físicos existen en ese mundo? (etiquetas, manifiestos, partituras, mapas, recibos, fichas técnicas)
- **Vernáculo**: ¿qué tipografías y colores ya usa ese mundo de forma natural?
- **Ritmo**: ¿el usuario está apurado, concentrado, explorando, disfrutando?
- **El gesto**: ¿cuál es el único elemento memorable que haremos con audacia?

Ejemplo — app de reservas para una bodega de vinos: materiales papel de algodón y corcho; artefactos etiquetas y fichas de cata; vernáculo serif clásica con versalitas, tintas burdeos y oro viejo; ritmo pausado; gesto: la ficha de cada vino maquetada como etiqueta.

## 2. Familias estéticas
| Familia | Rasgos | Va bien con | Riesgo |
|---|---|---|---|
| Editorial | Serif de contraste, grandes márgenes, columnas, capitulares | Medios, cultura, lujo, Leer | Lentitud en Operar |
| Suiza / tipográfica | Grotesca, grid estricto, asimetría, color plano | Instituciones, herramientas, B2B | Frialdad |
| Brutalista | Estructura expuesta, bordes duros, tipografía cruda | Arte, música, contracultura | Usabilidad si se exagera |
| Neobrutalista | Bloques de color, sombras desplazadas, bordes gruesos | Consumo joven, juegos, creadores | Cliché si es inercia |
| Minimal cálido | Neutros teñidos, mucha aire, una serif suave | Bienestar, hogar, artesanía | Indistinción |
| Técnico / instrumental | Densidad, mono para datos, retículas, estados claros | Dev tools, finanzas, operación | Árido |
| Retro-futurista | Cromados, curvas de los 70–80, tipografía display | Música, tech de consumo, eventos | Kitsch |
| Orgánico | Formas suaves, texturas, ilustración, paleta natural | Alimentación, sostenibilidad, infancia | Infantil |
| Lujo | Contraste alto, serif fina, negro/marfil, fotografía | Moda, hotelería, joyería | Frío o vacío |
| Lúdico / maximalista | Color saturado, capas, ilustración, movimiento | Juegos, campañas, eventos | Ruido |
| Documental | Fotografía protagonista, tipografía sobria, pies de foto | ONGs, periodismo, viajes | Depende de buenas imágenes |

## 3. Emparejamientos tipográficos
El catálogo completo (65 pares, con idioma y mood) está en `data/fonts.csv`: `python scripts/aurix.py search "<sujeto o mood>" -d font`. Los marcados `saturated=yes` son los que más repiten las UIs generadas: úsalos solo con una razón que no sea la inercia.

Selección por carácter (todas en Google Fonts):
- **Editorial / cultura**: Gloock + Hanken Grotesk · Brygada 1918 + Red Hat Text · Petrona + Schibsted Grotesk
- **Institucional / legal**: Libre Caslon Text + Work Sans · Bitter + Mulish (sector público)
- **Lujo / moda**: Bodoni Moda + Albert Sans · EB Garamond + Manrope · Italiana + Jost (spa)
- **Cálido / alimentación**: Young Serif + Figtree · Besley + Albert Sans · Shrikhand + Nunito (lúdico)
- **Producto preciso**: Geist + Geist Mono · Familjen Grotesk + Azeret Mono (datos) · Hanken Grotesk + JetBrains Mono (dev)
- **Expresivo**: Bricolage Grotesque + Figtree · Unbounded + Onest · Archivo Black + Archivo (suizo audaz)
- **Industrial / deporte**: Big Shoulders Display + Barlow · Bebas Neue + Archivo
- **Accesible**: Atkinson Hyperlegible Next · Lexend
- **Otros sistemas de escritura**: Noto Sans JP + Shippori Mincho · Noto Sans SC/KR · Readex Pro + Noto Naskh Arabic · Golos Text (cirílico) · Be Vietnam Pro

**Display de un solo uso** (solo el gesto): Abril Fatface, Righteous, Bungee, Rubik Mono One, Dela Gothic One, Climate Crisis, Instrument Serif itálica.

**Mono para datos/código**: JetBrains Mono, Geist Mono, Martian Mono, Azeret Mono, Red Hat Mono.

## 4. Recetas de paleta
Construye en este orden: fondo → texto → superficie → texto atenuado → acento → estados. Comprueba cada par con `contrast.py`.

- **Derivada del material**: toma el color dominante del material del sujeto (corcho, acero, arcilla) como neutro teñido; el acento sale de un artefacto (tinta de etiqueta, señal de seguridad).
- **Monocroma + un acento**: una escala de 9 pasos de un matiz + un acento complementario usado < 10%.
- **Dúo tonal**: dos matices de fuerza similar, uno para estructura y otro para acción.
- **Alto contraste editorial**: marfil/carbón + un rojo, verde o azul de tinta.
- **Oscura con elevación**: fondo L≈12–16% (oklch), superficies +3–5% de L por nivel, acento con croma un poco menor que en claro.

Puntos de partida por sujeto (ajusta, no copies):
| Sujeto | Fondo | Texto | Acento |
|---|---|---|---|
| Salud / clínica | #F6F8F7 | #1D2B28 | #2F7D6D |
| Finanzas | #F7F7F4 | #16181D | #1F4FD1 |
| Alimentación | #FBF6EE | #2A1F17 | #C2410C |
| Legal / sector público | #F8F7F3 | #1B1F24 | #7A1F2B |
| Dev tool (oscuro) | #121417 | #E6E8EB | #7DD3FC |
| Moda / lujo | #F4F1EC | #121212 | #8C6A3F |
| Infancia / educación | #FFFBF2 | #22223B | #F59E0B |
| Sostenibilidad | #F3F5EE | #1F2A1C | #4D7C0F |

## 5. Patrones de landing
Elige por el trabajo de la página, no por costumbre.
- **Demostración directa**: el producto en acción arriba, explicación debajo. Para productos visuales.
- **Problema → solución → prueba → CTA**: B2B y servicios.
- **Narrativa por capítulos**: historia de marca, lanzamientos.
- **Catálogo**: e-commerce, plantillas; la cuadrícula es el contenido.
- **Comparativa**: precios, migraciones ("frente a X").
- **Evento**: fecha, lugar, cartel, inscripción — el cartel es el hero.
- **Documento vivo**: changelog o manifiesto como página principal.

## 6. Calibración por modo
| Modo | Variación | Movimiento | Densidad | Nota |
|---|---|---|---|---|
| Persuadir | 5–8 | 4–7 | 3–5 | Un gesto memorable, CTA claro |
| Operar | 2–4 | 1–3 | 6–9 | Calma, atajos, estados, tablas legibles |
| Leer | 3–5 | 1–2 | 3–5 | Medida, ritmo vertical, navegación de contenidos |
| Vivir | 6–10 | 5–10 | variable | La expresión es el producto; el piso de accesibilidad sigue vigente |
