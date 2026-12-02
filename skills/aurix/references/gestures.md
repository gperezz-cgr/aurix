# Gestos

Comando: `/aurix gestos` (gestures). Arrastrar, deslizar, hojas inferiores (sheets), cajones, tarjetas descartables, modales que se cierran deslizando. Un gesto bien hecho se siente como mover un objeto físico; uno mal hecho, como pelear con la página.

## Principios
1. **Seguimiento 1:1.** Mientras el dedo está abajo, el elemento se mueve exactamente lo que se mueve el dedo, sin curva ni retraso. Usa valores de movimiento o `transform` directo en `pointermove`, nunca estado de React por fotograma.
2. **Resistencia en los bordes (rubber-band).** Más allá del límite, el elemento sigue pero cada vez menos: `desplazamiento = límite + exceso × factor`, con factor decreciente (p. ej. `exceso * 0.35` o una curva logarítmica). Nunca un tope seco.
3. **Decidir por distancia o velocidad.** Al soltar, se completa la acción si se superó el umbral de distancia (≈ 30–50 % del recorrido) **o** si la velocidad de salida es alta (≈ 0,5 px/ms o más), aunque la distancia sea corta. Un golpe rápido corto debe cerrar.
4. **Conservar el impulso.** La animación de llegada arranca con la velocidad que traía el dedo (resorte con velocidad inicial), no desde cero. Si vuelve a su sitio, también.
5. **Valores derivados.** Todo lo que acompaña al gesto se calcula del progreso: opacidad del fondo, escala de la vista de atrás, radio de esquinas, rotación de una tarjeta (≈ ±10–15° al máximo). Un solo número de progreso (0–1) alimenta todo.
6. **Interrumpible.** Tocar algo que aún está animando lo atrapa donde está y vuelve a seguir al dedo.

## Patrones
| Patrón | Notas clave |
|---|---|
| **Hoja inferior** | puntos de anclaje (cerrada / media / completa); arrastre desde el asa **y** desde el contenido si está en scroll 0; fondo atenuado según el progreso; cierre con golpe hacia abajo |
| **Cajón lateral** | se abre desde el borde (zona de 16–24 px), sigue al dedo, el contenido de atrás se desplaza o atenúa |
| **Tarjeta descartable** | rota según el desplazamiento horizontal, indicador de la acción (me gusta / descartar) que aparece con el progreso, salida con la velocidad del gesto |
| **Deslizar en fila** (acciones) | revela acciones detrás; un deslizamiento completo ejecuta la principal; siempre una alternativa sin gesto (menú) |
| **Reordenar** | levanta el ítem (escala leve + sombra), los demás se apartan con layout animado, soltar con resorte |
| **Modal descartable** | arrastre hacia abajo lo encoge y atenúa el fondo; soltar bajo el umbral lo devuelve |

## Convivencia con el scroll
- `touch-action` correcto: `pan-y` en un elemento que se arrastra en horizontal, `none` solo en lienzos.
- Bloquea la dirección tras los primeros ~8–10 px: si el movimiento es más vertical que horizontal, cede al scroll.
- En hojas con contenido desplazable: el gesto de cierre solo empieza si el contenido está arriba del todo.
- `overscroll-behavior: contain` en contenedores para que el scroll no arrastre la página.

## Accesibilidad (no negociable)
- Todo lo que se hace con un gesto se puede hacer con un botón o el teclado (cerrar, descartar, reordenar con flechas).
- Foco gestionado al abrir y cerrar hojas y cajones; `Esc` cierra.
- Reduced motion: el gesto sigue funcionando, pero las llegadas son cortas y sin sobrepaso.

## Herramienta
Pointer Events nativos bastan para casos simples. Para resortes, velocidad e impulso, usa la librería de movimiento ya instalada (o elige una con `/aurix librerias`). En nativo: gestos del sistema (`platforms.md`).

## Verificación
Prueba con toque real o emulado: golpe rápido corto (debe completar), arrastre lento hasta la mitad (debe volver), arrastre más allá del borde (resistencia), interrumpir a mitad de animación, y scroll vertical encima de un elemento horizontal. Declara de dónde viene la evidencia (emulado, sintetizado o dispositivo real).
