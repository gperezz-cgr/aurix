# Movimiento

Comando: `/aurix animar` (animate). El movimiento explica estado, relación y jerarquía — o crea **un** momento ganado.

Submodos (segunda palabra):
| Submodo | Qué hace | Edita código |
|---|---|---|
| *(ninguno)* | Diseña y construye la animación pedida | sí |
| `oportunidades` (find) | Dónde el movimiento ayudaría y dónde debe quedarse quieto | no |
| `quitar` (remove) | Elimina o acorta lo que no se gana su lugar | sí |
| `revisar` (review) | Revisión estricta antes de fusionar: Aprobar / Bloquear | no |
| `plan` (improve) | Auditoría de todo el movimiento del repo con planes listos para delegar | no |

## 1. ¿Animar o no? (decide antes de todo)
La frecuencia manda. Cuantas más veces ve alguien algo, menos debe moverse.

| Frecuencia | Ejemplos | Tratamiento |
|---|---|---|
| Decenas de veces por hora | menú de comandos, resaltado al navegar con teclado, pestañas, toggles | nada o ≤ 120 ms, solo opacidad; **cero** movimiento en acciones de teclado |
| Varias veces por sesión | dropdown, popover, toast, modal | una entrada corta (150–250 ms), sin escalonado |
| Pocas veces | onboarding, éxito de un pago, primera carga de un panel | aquí sí cabe un momento coreografiado |
| Una vez | hero de la landing, revelación de marca | el gesto del contrato de dirección |

Anima solo si el movimiento **explica** algo (de dónde viene, a dónde va, qué cambió, qué está conectado) o si es el gesto elegido. La decoración pura que se repite es ruido.

## 2. Tesis antes de código
Escribe en 3 líneas: el momento focal (si lo hay), qué continuidad debe sentirse (lista → detalle, paso → paso), qué feedback necesita cada acción, y el presupuesto de rendimiento.

## 3. Herramienta
Usa la más simple que haga el trabajo, y la que ya esté en el repo:
1. **Transición CSS** — cambios entre dos estados (hover, abierto/cerrado). Interrumpible por naturaleza.
2. **Keyframes CSS** — secuencias fijas, bucles, entradas con `@starting-style`.
3. **WAAPI** (`el.animate()`) — control desde JS (pausar, invertir, encadenar) sin dependencia.
4. **Librería de movimiento** (Motion u otra ya instalada) — resortes, gestos, layout compartido, salida de elementos que se desmontan en React.
No añadas una librería para una transición de opacidad.

## 4. Duraciones
| Uso | Duración |
|---|---|
| Feedback inmediato (press, toggle) | 100–150 ms |
| Cambio de estado rutinario | 150–300 ms |
| Layout, overlay, transición de vista | 300–500 ms |
| Entrada focal deliberada | 500–800 ms |

- La salida dura ≈ 60–70 % de la entrada.
- Operar: 150–250 ms y nada de coreografías de carga. Persuadir/Vivir: un momento orquestado.

## 5. Curvas y resortes
- Entradas: ease-out pronunciado, p. ej. `cubic-bezier(.16, 1, .3, 1)` o `cubic-bezier(.23, 1, .32, 1)`. Las curvas por defecto del navegador (`ease`, `ease-in-out`) se sienten genéricas: define las del sistema como tokens.
- Salidas: ease-in suave `cubic-bezier(.4, 0, 1, 1)`, más cortas.
- **Nunca ease-in en una entrada**: arranca lento justo cuando el usuario espera respuesta.
- Resortes para lo que sigue al dedo o debe sentirse físico (hojas, arrastres, layout): rebote bajo (amortiguación alta). Los resortes conservan la velocidad si se interrumpen; las curvas no.
- Rebote o elástico visible solo si el mundo es lúdico, nunca por reflejo.

## 6. Oficio de componente
- **Press:** `scale(.96–.98)` en `:active`, 100 ms; nunca mueve el layout.
- **Origen:** popovers, menús y tooltips crecen desde su disparador (`transform-origin` hacia el botón), no desde el centro. Los modales centrados pueden crecer desde el centro.
- **Nunca desde cero:** entra desde `scale(.9–.97)` + opacidad, no desde `scale(0)`. Desde cero se ve como un salto, no como una aparición.
- **Tooltips en grupo:** el primero espera (≈ 400–600 ms); mientras uno esté abierto, los vecinos aparecen al instante y sin animación. Cerrar: sin demora perceptible.
- **Interrumpible:** un toggle pulsado dos veces rápido debe volver desde donde está, no terminar la animación anterior. Prefiere transiciones o resortes a keyframes para estados reversibles.
- **Hover:** no muevas el elemento bajo el cursor; mueve un hijo (icono, flecha) o cambia color. Hovers solo con `@media (hover: hover)`. Retrasa previsualizaciones solo al entrar.
- **Listas que cambian:** anima la entrada del ítem nuevo y deja que los demás se desplacen con layout animado; no re-animes toda la lista.

## 7. Coreografía (varios elementos a la vez)
1. **Roles:** un elemento **principal** (lleva el significado: mayor recorrido, primero), **apoyo** (sigue, recorrido menor) y **detalle** (solo opacidad, al final). Si todos hacen lo mismo, no hay coreografía, hay ruido.
2. **Relación por pares:** para cada par decide si se mueven **juntos**, **solapados** (escalonado) o **en secuencia** (uno espera al otro). Lo que viaja junto se lee como una sola cosa.
3. **Escalonado:** 30–60 ms entre elementos y el conjunto termina en ≤ 300–400 ms. Más de ~8 ítems: escalona solo los primeros, el resto entra junto.
4. **Salir antes de entrar:** cuando una vista se transforma en otra (pastilla → tarjeta, lista → detalle), retira el contenido viejo rápido (≈ 80–120 ms, solo opacidad) y empieza el nuevo mientras la forma aún crece. Un fundido cruzado durante el cambio de tamaño se ve sucio.
5. **Una sola entrada por vista:** si la página ya animó, los componentes internos no vuelven a animar su llegada (evita la entrada en capas).

## 8. Reglas de material
- Anima `transform` y `opacity` (y `filter`, `clip-path` con cuidado). Evita `width`, `height`, `top`, `left`, márgenes: usa transformaciones, FLIP o `grid-template-rows: 0fr → 1fr`.
- Nunca `transition: all`.
- Nunca bloquees la interacción mientras algo anima.
- `will-change` solo durante la animación.
- Nada que parpadee más de 3 veces por segundo.

## 9. Rendimiento (60 fps)
Diagnostica antes de tocar código: graba un perfil y nombra la causa del fotograma perdido.
| Síntoma | Causa típica | Corrección |
|---|---|---|
| Tirones al animar tamaño o posición | propiedades de layout/paint | `transform`/`opacity`; FLIP |
| Va bien en reposo, se traba con la página ocupada | animación en el hilo principal (JS por frame) | transición CSS, WAAPI o la ruta acelerada de la librería |
| React se re-renderiza cada frame | estado de React por fotograma | valores de movimiento fuera del estado, refs, CSS variables locales |
| Todo se vuelve lento al animar una variable | custom property heredada por todo el árbol | declárala en el elemento animado o con `@property` sin herencia |
| Memoria y capas disparadas | `will-change` en todas partes, sombras/blur grandes animados | `will-change` puntual; anima la opacidad de una capa de sombra precalculada |

## 10. Reduced motion (obligatorio)
Con `prefers-reduced-motion: reduce`: elimina desplazamientos y escalas grandes; conserva opacidad, color y feedback de estado. El contenido debe ser completo y legible sin animación.

## 11. Técnicas modernas (mejora progresiva)
- View Transitions API (misma página y entre documentos; Firefox puede no soportar cross-document).
- `@starting-style` para animar la entrada de elementos que aparecen (dialog, popover).
- Scroll-driven animations (`animation-timeline: scroll()/view()`) con fallback estático.
- `@property` para animar custom properties (contadores, degradados).
Recetas listas en `data/motion.csv` (`scripts/aurix.py search "<efecto>" -d motion`). Gestos (arrastrar, deslizar, hojas): `gestures.md`.

## 12. Vocabulario (traduce lo que el usuario describe)
| Lo que dicen | Término | Nota |
|---|---|---|
| "que vayan apareciendo uno tras otro" | escalonado (stagger) | §7.3 |
| "que salte un poco al aparecer" | pop-in (escala + opacidad con leve sobrepaso) | no confundir con rebote |
| "que rebote" | rebote / resorte con poca amortiguación | solo mundos lúdicos |
| "que la tarjeta se convierta en la página" | layout compartido / transición de elemento compartido | View Transitions o layout de la librería |
| "que el resto se acomode solo" | animación de layout | FLIP |
| "que siga al dedo" | seguimiento 1:1 | `gestures.md` |
| "que se estire al llegar al borde" | rubber-band (resistencia elástica) | `gestures.md` |
| "que se mueva con el scroll" | scroll-driven / parallax | con fallback |
| "que se dibuje la línea" | trazado SVG (`stroke-dashoffset`) | |
| "que tiemble el campo con error" | shake | corto, 1 vez, nunca solo color |
| "que el número cuente" | contador animado / number flow | `tabular-nums` |
| "que no parpadee al pasar el mouse" | flicker de hover | el elemento se movía bajo el cursor |

## 13. Submodos

### `oportunidades` (solo lectura)
Recorre las superficies, clasifica cada elemento por frecuencia (§1) y propone movimiento solo con propósito. Cada propuesta: elemento · propósito · propiedades · curva · duración · origen. Incluye una lista **"debe quedarse quieto"** con el porqué. Máximo 5 propuestas, ordenadas por impacto.

### `quitar`
Busca: movimiento en acciones de teclado, superficies de alta frecuencia, datos funcionales (tablas, cifras que se leen rápido), decoración en bucle, entradas en capas, escalonados largos. Elimina o acorta, y entrega dos listas: **quitado/acortado** y **conservado** (con su razón).

### `revisar` (antes de fusionar)
Revisa curva, duración, `transform-origin`, propiedades animadas, interrumpibilidad, reduced motion, `transition: all`, hovers en pantallas táctiles, entradas desde cero. Cada hallazgo:

| archivo:línea | Antes | Después | Por qué |
|---|---|---|---|
| `Menu.tsx:42` | `ease-in 300ms` | `cubic-bezier(.23,1,.32,1) 180ms` | entrada lenta al inicio; menú frecuente |

Termina con un veredicto explícito: **APROBAR** o **BLOQUEAR** (bloquea si hay un hallazgo de accesibilidad o una entrada con ease-in en un elemento frecuente).

### `plan` (auditoría completa)
Inventario de todas las superficies animadas, hallazgos ordenados por impacto/esfuerzo, y cada corrección como un **plan autocontenido** (archivo, valores exactos antes/después, cómo verificar) que otro agente más barato pueda aplicar sin contexto. No toques el código hasta que el usuario elija qué aplicar.

## 14. Verificación
Graba o captura el estado inicial, intermedio y final; repite con reduced-motion activado. Pulsa dos veces rápido cada control animado (interrumpibilidad). Revisa a 60 fps en un equipo modesto (si cae bajo 50, simplifica). `slop_scan.py --scope motion`.
