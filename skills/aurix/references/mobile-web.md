# Web que se siente nativa

Comando: `/aurix nativo` (mobile-native). Para apps web y PWA en pantallas táctiles: que no parpadee al tocar, no salte, no haga zoom solo y respete la muesca. Trabaja por síntoma: el usuario describe lo que ve, tú aplicas la corrección conocida.

## Síntoma → corrección
| Síntoma | Causa | Corrección |
|---|---|---|
| Flash gris/azul al tocar | resaltado de toque del navegador | `-webkit-tap-highlight-color: transparent` y un estado `:active` propio |
| El hover se queda "pegado" tras tocar | `:hover` sin condición | envuelve hovers en `@media (hover: hover) and (pointer: fine)` |
| Retraso al tocar | doble toque para zoom | `touch-action: manipulation` en controles; viewport correcto |
| La página hace zoom al enfocar un input (iOS) | fuente del campo < 16px | `font-size: 16px` (o más) en input, select y textarea en móvil |
| El layout salta al aparecer/ocultar la barra del navegador | `100vh` | `100dvh` / `min-h-dvh`; `svh` para lo que no debe moverse |
| Contenido bajo la muesca o el indicador de inicio | sin áreas seguras | `viewport-fit=cover` + `padding: env(safe-area-inset-*)` en barras fijas |
| El teclado tapa el campo o la barra inferior | viewport no reacciona al teclado | `interactive-widget=resizes-content` en el meta viewport o `visualViewport`; barras fijas que se recolocan |
| Al desplazar un modal se mueve la página de atrás | scroll encadenado | `overscroll-behavior: contain`; bloquea el scroll del body mientras está abierto |
| Pull-to-refresh accidental en una app | gesto del navegador | `overscroll-behavior-y: contain` en el contenedor raíz (solo si la app tiene su propio refresco o no lo necesita) |
| Texto que se agranda solo al girar | ajuste automático de texto | `-webkit-text-size-adjust: 100%` |
| Selección de texto o menú contextual al mantener pulsado un botón | comportamiento por defecto | `user-select: none` y `-webkit-touch-callout: none` **solo** en controles, nunca en contenido |
| Scroll con tirones en listas largas | demasiados nodos o sombras pesadas | virtualiza; sombras estáticas; `content-visibility: auto` |
| Imágenes que se arrastran como "fantasma" | arrastre nativo | `draggable="false"` en imágenes de interfaz |
| Barra de estado que no combina | sin color de tema | `<meta name="theme-color">` con variantes claro/oscuro |
| Botones demasiado pequeños | objetivos < 44 px | mínimo 44×44, 8 px de separación, acciones frecuentes en la zona del pulgar |

## Sensación nativa
- Transiciones entre vistas tipo pila (la nueva entra desde la derecha, la anterior se desplaza un poco y se atenúa) con View Transitions; volver con gesto desde el borde si la plataforma no lo da.
- Hojas inferiores en lugar de modales centrados para acciones contextuales (`gestures.md`).
- Feedback inmediato al tocar (≤ 100 ms), aunque la acción tarde: estado presionado, luego progreso.
- Barra inferior para 3–5 destinos principales; iconos con etiqueta.
- Sin hovers decorativos: en táctil no existen.

## Cómo reportar
Cada corrección se marca como **verificada en código** (se ve en el CSS/HTML) o **requiere dispositivo real** (teclado virtual, muesca, gestos del sistema, rendimiento). No declares resuelto lo segundo sin haberlo probado.

## Verificación
Emulación móvil a 375 px con toque, rotación, teclado (si el emulador lo permite) y `slop_scan.py --scope a11y,layout` (detecta `100vh`, zoom bloqueado e inputs con fuente pequeña). Lo que dependa del dispositivo, dilo en la entrega.
