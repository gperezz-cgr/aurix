# Catálogo anti-slop

"Slop" es la estética promedio a la que converge una interfaz cuando nadie toma decisiones: se reconoce al instante como generada. Este catálogo sirve para la **Pasada 2** del plan de tokens y para la crítica.

**Importante:** son valores por defecto a evitar, no prohibiciones absolutas. Si el brief pide explícitamente uno de estos rasgos (por ejemplo, un look neobrutalista con sombras duras), el brief gana. Lo que se evita es llegar a ellos *por inercia*.

## Tipografía
| Señal | Por qué delata | Alternativa |
|---|---|---|
| Inter / Roboto / Arial / system-ui para todo | La elección "segura" de cualquier proyecto | Fuente elegida por el sujeto (ver `directions.md`) |
| Las "alternativas de moda" de siempre: Fraunces, Playfair Display, Cormorant, Lora, Crimson, Newsreader, Syne, Space Grotesk, Space Mono, IBM Plex, DM Sans/Serif, Outfit, Plus Jakarta Sans, Instrument Sans, Inter como display | Son lo que la IA elige cuando intenta no elegir Inter | Úsalas solo con una razón ajena a la inercia (marca, idioma, licencia) |
| Una palabra del titular en color de acento o degradado | Tic de plantilla | Jerarquía por tamaño, peso o una sola decisión tipográfica |
| Eyebrow en versalitas con tracking amplio sobre cada titular | Relleno que no aporta información | Quitarlo; si hace falta contexto, que sea contenido real |
| Monospace como disfraz "técnico" en etiquetas | Estilo sin función | Mono solo para código y datos que lo necesitan |
| Fuentes de sistema pesadas (Impact, Arial Black) como display | Display sin carácter | Una display con oficio o una serif de contraste |
| Texto en degradado | Firma de landing genérica | Color sólido con buena jerarquía |

## Color
| Señal | Alternativa |
|---|---|
| Degradado violeta → azul (o rosa → naranja) en hero y botones | Paleta derivada del sujeto, acento sólido |
| Fondo crema (≈ #F4F1EA) + serif + acento terracota (≈ #D97757) por defecto | Solo si el sujeto lo justifica |
| Negro casi puro + verde ácido / bermellón "de diseñador" | Ídem |
| Estilo "periódico": filetes finos, radio 0, columnas densas, sin razón editorial | Solo para sujetos realmente editoriales |
| Tinta plana + sombras duras desplazadas (neobrutalismo por defecto) | Solo si el mundo es neobrutalista |
| Kit SaaS: tarjetas redondeadas idénticas, sombra gris uniforme, lavados de degradado | Contenedores según el contenido; una lógica de profundidad |
| Negros "de plantilla" #0B0B0B / #111 sin matiz | Negro teñido de la marca |
| Gris neutro puro sobre superficies de color | Neutros teñidos |
| Modo oscuro elegido porque "es tech" | Elegir por contexto de uso |
| Halo/glow de color alrededor de tarjetas o botones | Profundidad con una lógica coherente o nada |

## Composición
| Señal | Alternativa |
|---|---|
| Hero con número gigante + etiqueta pequeña + acento | Abrir con lo más característico del mundo del sujeto |
| Tres (o seis) tarjetas idénticas icono + título + texto como estructura de página | Estructura que refleje el contenido real: lista, tabla, narrativa, comparación |
| Tarjetas dentro de tarjetas | Una sola capa de contenedor |
| Numeración 01 / 02 / 03 en secciones que no son secuencia | Numerar solo pasos reales |
| Todo centrado | Alineación decidida, normalmente a la izquierda |
| Borde de color en un solo lado de una caja redondeada | Fondo sutil o ícono de estado |
| Sombras duras desplazadas fuera de un mundo neobrutalista | Una lógica de elevación |
| Vidrio/blur como decoración sin nada detrás | Superficies sólidas |
| Sparklines, anillos de progreso o rectángulos redondeados como relleno de contenido | Datos reales o nada |
| Sección de testimonios con avatares genéricos y 5 estrellas | Prueba concreta del sujeto: cifras, logos reales, casos |
| Modal para una tarea que no necesita interrumpir | Inline, drawer o página |
| Máscaras geométricas (círculos, blobs) para recortar fotos de personas u objetos | Recorte real con canal alfa, o la foto entera |
| Claro u oscuro elegido por la categoría ("es tech → oscuro") | Elegir por la escena física de uso |
| Primer viewport = header + titular + párrafo + dos botones | Una tesis visual: el sujeto funcionando |
| Símbolos cargados (militares, de odio, supremacistas) como ornamento | Nunca, aunque "se vean bien" |

## Movimiento
| Señal | Alternativa |
|---|---|
| Fade-and-slide-up en cada sección al hacer scroll | Un solo momento coreografiado |
| Hover con elevación en cada tarjeta | Hover solo en lo clicable, con feedback proporcional |
| `transition: all` | Propiedades explícitas |
| Animaciones de entrada que retrasan el contenido | Contenido visible de inmediato; el movimiento acompaña |

## Iconografía e imagen
| Señal | Alternativa |
|---|---|
| Emoji o caracteres Unicode como iconos | Set de iconos coherente en SVG (Lucide, Phosphor, Heroicons, el del repo) |
| Mezcla de sets de iconos y grosores | Un set, un grosor |
| Blobs y formas abstractas de relleno | Imagen o ilustración del sujeto, o espacio en blanco |
| Fotos de stock genéricas (gente sonriendo a un portátil) | Imagen real del producto o del mundo del sujeto |

## Copy
| Señal | Alternativa |
|---|---|
| "Desbloquea el poder de…", "Lleva tu X al siguiente nivel", "Sin esfuerzo" | Lo que el producto hace, concreto |
| Meta-cadenas con punto medio ("Rápido · Seguro · Escalable") | Una frase con sustancia |
| Etiquetas "PALABRA — fragmento" | Encabezado claro |
| Flecha "→" al final de cada enlace | Solo en el CTA que la necesite |
| Lorem ipsum o "Feature 1, Feature 2" | Contenido verosímil del sujeto |

## Detección automática
`python scripts/slop_scan.py <src>` detecta de forma determinista buena parte de este catálogo (59 reglas: `--list-rules`). Lo que no puede ver (especificidad, si la estructura refleja el contenido, si el gesto existe) lo juzgas tú en la crítica.

## Prueba rápida
Tapa el logo. Si la pantalla podría pertenecer a cualquier otra startup, todavía es slop: vuelve a la Fase 2 y busca qué es lo característico del sujeto.
