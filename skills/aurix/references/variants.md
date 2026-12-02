# Variantes

Comando: `/aurix variantes <elemento> [n] [dirección]`. Genera opciones de un elemento concreto (hero, tarjeta de precio, tabla, navegación) para elegir viendo, no imaginando. Por defecto 3, máximo 8.

## Fase A — Bloqueo de identidad
Escribe en una frase los valores reales que hay en pantalla: superficie y acento, fuentes, layout, tratamiento de superficie y voz. Esto es lo que las variantes **conservan** por defecto.

## Fase B — Modo
- **Por defecto: preservar identidad.** Paleta y voz coinciden con el bloqueo; cambia la forma.
- **Ruptura:** solo si el usuario pide explícitamente un rediseño del elemento.

## Fase C — Ejes
Cada variante cambia un **eje principal distinto** de estos seis:
1. Jerarquía (qué domina)
2. Topología del layout (columna, split, rejilla, superpuesto)
3. Sistema tipográfico (escala, familia display, tratamiento)
4. Estrategia de color (contenida → comprometida…)
5. Densidad
6. Descomposición estructural (qué se agrupa, qué se separa)

Una palabra de dirección del usuario orienta las variantes: audaz, sereno, destilar, pulir, tipografía, color, layout, adaptar, animar, deleite, overdrive. Si la petición es vaga, haz una pregunta.

## Fase D — Prueba del entrecerrado
Desenfoca mentalmente las tres: si dos se parecen, cambia una. En modo por defecto, verifica además que paleta y voz siguen el bloqueo.

## Entrega
- **Con servidor de desarrollo**: inserta las variantes en el sitio real en un único cambio, una sola raíz por variante, la primera visible y las demás con `hidden`, más un selector temporal (botones 1/2/3 fijos en una esquina, marcados `data-aurix-variant`). Hasta 0–4 parámetros ajustables por variante como custom properties (`--p-escala`, `--p-densidad`) según su peso visual.
- **Selector de prototipo** (obligatorio con servidor):
  - Una variante a la vez, a tamaño real y en su contexto; nunca miniaturas lado a lado en el sitio real (engañan sobre escala y ritmo).
  - Cambio instantáneo con las teclas `1`–`9` y con los botones numerados; la variante activa se marca (`aria-pressed`).
  - Si la variante anima, tecla `R` para **repetir** la animación desde el estado inicial (reinicia el nodo o la clase).
  - La elección vive en la URL (`?v=2`) para poder compartirla y recargar sin perderla.
  - El selector no roba el foco ni tapa contenido importante; se oculta con `H`.
- **Variantes con movimiento**: cada una con su curva y duración declaradas en un comentario, para comparar sensaciones y no solo formas.
- **Sin servidor**: un archivo autocontenido `aurix-variants.html` con las variantes lado a lado (o con pestañas) usando los tokens del proyecto.
- Muestra capturas de cada una si hay navegador.

## Aceptar
Cuando el usuario elija: mueve el CSS de la elegida a la hoja real, fija los valores de los parámetros, elimina el selector, los envoltorios y todo atributo `data-aurix-*`. Verifica con `grep -r "data-aurix" src/` que no queda nada. Nunca dejes variantes muertas en el código.

## Prohibido
No ejecutes `contexto` ni `documentar` dentro de una sesión de variantes; no actúes sobre producción; no debilites la CSP para inyectar nada.
