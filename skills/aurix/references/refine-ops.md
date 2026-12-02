# Operaciones de refinamiento

Para el modo **Refinar**: la identidad existente se preserva; cambias la intensidad de un eje sobre **un objetivo nombrado**. Si el usuario no nombra el objetivo, elige el que más rinde y dilo. Después: Fase 5 (verificar) y Fase 7 (entrega).

Si una operación pide un color, fuente o primitiva **nueva** en el sistema, pregunta antes.

| Comando | El usuario dice… |
|---|---|
| `pulir` | "pule", "déjalo listo para producción" |
| `audaz` | "aburrido", "dale vida", "más impacto" |
| `sereno` | "recargado", "ruidoso", "cansa" |
| `destilar` | "simplifica", "sobra todo" |
| `endurecer` | "que no se rompa", "casos raros", "i18n" → `interaction.md` |
| `animar` | "anímalo", "transiciones" → `motion.md` |
| `colorear` | "muy gris", "falta color" → `color.md` |
| `tipografia` | "la tipografía no funciona" → `typography.md` |
| `layout` | "espaciado raro", "desordenado" → `layout.md` |
| `adaptar` | "en móvil se ve mal" → `responsive.md` |
| `optimizar` | "va lento", "pesa" |
| `onboarding` | "primer uso", "pantalla vacía" |
| `deleite` | "dale personalidad", "que enamore" |
| `overdrive` | "algo nunca visto", "sorpréndeme", "efecto wow" |
| `clarificar` | "los textos no se entienden" → `ux-writing.md` |

## Pulir
Refinamiento puro, sin rediseño encubierto. Clasifica cada desvío: token faltante · implementación aislada · desajuste conceptual · defecto local. Triage en este orden:
1. Rutas rotas o bloqueadas. 2. Estados faltantes. 3. Flujo, responsive y deriva del sistema. 4. Inconsistencias visuales y de movimiento. 5. Limpieza.
Luego la pasada de detalles: alineaciones a la escala, `text-wrap: balance`, números tabulares, `::selection`, `caret-color`, `accent-color`, `text-underline-offset`, scrollbars, iconos ópticamente alineados, radios coherentes, transiciones con propiedades explícitas, consola sin errores, sin saltos de layout. **Quita un accesorio** antes de terminar. Si hay una crítica guardada, cierra sus P0/P1.

## Audaz
Eleva el objetivo al nivel expresivo que ya tienen sus vecinos, con el vocabulario del propio sistema: más contraste de escala (titular más grande, cuerpo igual), un gesto más decidido (recorte de imagen, display, bloque de color), más espacio negativo alrededor del foco. Prueba del esqueleto: sin texto, ¿la estructura sigue comunicando? No llenes de efectos.

## Sereno
Saturación al 70–85 %, acento en ~10 % de la superficie, pesos un paso abajo (900→600, 700→500), distancias de movimiento de 10–20px en vez de 40, ease-out suave, sin rebotes. Menos bordes y sombras. Nunca gris sobre color: un tono más oscuro del matiz. Conserva la personalidad y el gesto principal.

## Destilar
Una acción primaria por vista. Paleta de 1–2 colores de marca + neutros. Una familia, 3–4 tamaños, 2–3 pesos. Una escala de espacio. Copy más corto en voz activa. Pregunta por cada elemento "¿qué pierde el usuario si lo quito?" y quita lo que no pierde nada. Elimina código muerto y variantes redundantes. Documenta lo que se quitó.

## Optimizar
Mide primero (Web Vitals: LCP < 2.5 s, INP < 200 ms, CLS < 0.1). Imágenes AVIF/WebP al 80–85 %, `srcset`, lazy-load bajo el pliegue, dimensiones declaradas. Fuentes con subset y `font-display`. Agrupa lecturas y escrituras del DOM; `content-visibility: auto` en secciones largas; `contain` en widgets. Quita librerías usadas para un efecto. Prueba en Android modesto y 3G. Mide después y reporta la diferencia.

## Onboarding
Objetivo: tiempo hasta el primer valor. Bienvenida breve, registro diferido si se puede, 1–3 conceptos clave, un primer éxito con datos de ejemplo. Tours de 3–7 pasos con saltar y repetir. Estado vacío de primer uso con 5 partes: qué aparecerá, por qué importa, siguiente acción, interés visual, ayuda contextual. Tooltips descartables. Guarda el progreso del onboarding por cuenta y versión.

## Deleite
Escribe la tesis de deleite en una frase. La respuesta escala con el esfuerzo y la consecuencia (celebra el primer proyecto publicado, no cada clic). Nunca falsees progreso; los errores llevan primero la salida; ninguna broma sobre dinero, privacidad o trabajo bloqueado; sin sonido sin permiso; el deleite nunca retrasa la tarea.

## Overdrive (más allá de lo convencional)
**Obligatorio:** propone 2–3 direcciones técnicas y espera la elección antes de escribir código. Un solo momento extraordinario por superficie, con mejora progresiva y fallback.
Técnicas: View Transitions (cross-document no en todos los navegadores), `@starting-style`, animaciones ligadas al scroll (fallback estático), `@property`, shaders WebGL (WebGPU solo con fallback a WebGL2), canvas con OffscreenCanvas/Workers, virtualización, Web Audio (requiere gesto del usuario), tipografía variable cinética, máscaras SVG, física ligera.
Objetivo 60 fps; si baja de 50, simplifica. Respeta reduced-motion y batería (pausa fuera de vista).

## Variantes
Para explorar opciones de un elemento sin decidir a ciegas: `variants.md`.
