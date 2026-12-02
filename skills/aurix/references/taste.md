# Aprender el gusto del usuario

Comando: `/aurix aprender` (learn). Convierte las correcciones de la sesión en reglas persistentes para que la próxima vez no haya que repetirlas.

## Qué cuenta como corrección
- **Explícita:** "no uses sombras", "los botones más compactos", "ese verde no".
- **Implícita:** el usuario editó a mano un archivo que generaste, pidió lo mismo dos veces con matices, revirtió un cambio, o eligió siempre la variante más sobria.

## Proceso
1. **Recoge** las correcciones de la sesión (y las ediciones manuales visibles en el diff) en una lista breve: qué se cambió, de qué a qué.
2. **Generaliza** con cuidado: un ajuste en un componente se vuelve una regla para todos los de su tipo ("las tarjetas no llevan sombra" → "superficies elevadas: borde de 1 px, sin sombra"). No generalices más allá de lo que la evidencia sostiene.
3. **No inventes el porqué.** Propón una razón probable y pregunta: "¿Es porque buscas un look más plano, o solo en esta vista?". Una pregunta a la vez.
4. **Elige el soporte:**
   - Regla de diseño → sección **Reglas de gusto** de `DESIGN.md` (ver plantilla).
   - Regla verificable mecánicamente (un color prohibido, `box-shadow` en tarjetas) → propón además una regla del linter del proyecto (stylelint, eslint) que lo compruebe; un chequeo automático es más fiable que una nota.
5. **Confirma** con el usuario antes de escribir. Muestra la regla final en una línea.

## Formato de cada regla
`- <regla en imperativo> — <alcance> — <origen: corrección del AAAA-MM-DD> — <razón confirmada>`

Ejemplo: `- Usa bordes de 1 px en lugar de sombras en superficies elevadas — tarjetas, popovers, menús — corrección del 2026-12-01 — prefiere un look plano y técnico`.

## Mantenimiento
- Al empezar cualquier trabajo, lee las Reglas de gusto: tienen la misma fuerza que el brief (ley 1).
- Si una regla nueva contradice una vieja, pregunta cuál manda y reemplaza; no acumules contradicciones.
- `aprender podar`: revisa las reglas, propone quitar las obsoletas o duplicadas y las que el código ya no respeta por decisión del usuario.

## Cuándo ofrecerlo
Al cerrar una sesión con dos o más correcciones de gusto, ofrece en una línea guardarlas. Nunca escribas reglas sin confirmación.
