# Color

Comandos: `/aurix colorear` (colorize) y la parte de color de `/aurix sereno`. El color da jerarquía, significado y atmósfera — en ese orden.

## Antes de tocar
Audita: compromisos de marca, roles existentes, si la jerarquía funciona en escala de grises (si no, el color está tapando un problema de layout), y todo lo que comunica solo con color.

## Roles, no muestras
Define roles y que cada color tenga un trabajo:
- **Lienzo y superficies**: fondo, superficie, superficie elevada (2–3 niveles).
- **Texto**: principal, atenuado, deshabilitado, sobre acento.
- **Acción**: primario, hover, foco (ring), selección.
- **Bordes**: sutil (separación) y fuerte (inputs, ≥ 3:1).
- **Estados**: éxito, aviso, peligro, información — cada uno con texto y superficie.
- **Datos**: categóricos (≤ 7), secuencial, divergente (ver `charts.md`).

`scripts/aurix.py system` genera todos estos roles en claro y oscuro con contraste verificado.

## Estrategias
| Estrategia | Cobertura del color de marca | Va bien con |
|---|---|---|
| Contenida | acento ≤ 10 % | Operar, Leer, finanzas, salud |
| Comprometida | un color al 30–60 % | marcas con identidad fuerte, Persuadir |
| Paleta completa | 3–4 roles con nombre | educación, infancia, editorial lúdico |
| Inmersiva | la superficie es el color | campañas, eventos, Vivir |

## Construcción
- Para paletas nuevas en web usa **OKLCH**: varía la luminosidad (L) para la escala, baja el croma cerca del blanco y del negro.
- Escalas de 9–11 pasos por matiz; los neutros llevan algo del matiz de la marca (croma 0.005–0.02).
- Nunca gris neutro puro sobre superficies de color: usa un tono más oscuro del propio matiz.
- Un acento principal; si todo es acento, nada lo es.

## Contraste (WCAG 2.2 AA)
- Texto normal ≥ 4.5:1 · texto grande (≥ 24px o ≥ 18.66px bold) ≥ 3:1 · controles, iconos e indicadores de foco ≥ 3:1 · AAA texto ≥ 7:1.
- Verifica también: estados hover/disabled, texto sobre imágenes (usa velo o sombra de texto), placeholders, overlays, ambos temas.
- `python scripts/contrast.py --matrix "#fondo" "#texto" "#acento" ...`
- No comuniques solo con color: añade icono, texto, patrón o forma. Simula daltonismo (protanopía, deuteranopía, tritanopía) en gráficos y estados.

## Modo oscuro
- Compuesto, no invertido. Fondo L ≈ 0.15–0.20 (no negro puro salvo OLED intencional), superficies suben L +0.03–0.05 por nivel de elevación.
- Texto principal no blanco puro (L ≈ 0.92–0.95).
- Acentos con algo menos de croma y más luminosidad que en claro.
- Sombras casi no se ven: la elevación se expresa con luminosidad de superficie y bordes.
- `color-scheme: light dark`; respeta `prefers-color-scheme` y permite override manual con `[data-theme]`.

## Más color (`colorear`)
1. Primero en estados y acción primaria. 2. Luego un bloque de identidad (una sección, el hero, la navegación). 3. Tiñe los neutros. 4. Mide cada par nuevo.

## Menos color (`sereno`)
Saturación al 70–85 %, acento en ~10 % de la superficie, quita colores sin trabajo, reemplaza bordes de color por neutros.

## Verificación
`slop_scan.py --scope color` (con `--design DESIGN.md` detecta colores fuera del sistema) + `contrast.py` + mirar la pantalla en escala de grises.
