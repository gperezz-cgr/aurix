# Crear: obra nueva de otro mundo

Proceso para `/aurix crear` y para cualquier superficie nueva o rediseño. Es la versión larga de las Fases 1–7 del SKILL.md.

## Índice
1. Decidir qué es verdad · 2. Preguntas por modo · 3. Cuánto inventar · 4. Construir el mundo · 5. Contrato de dirección · 6. Construir · 7. Inspeccionar · 8. Revisión de cierre · 9. Documentar

---

## 1. Decidir qué es verdad
Antes de imaginar nada, clasifica la autoridad visual existente (lee `PRODUCT.md`, `DESIGN.md`, tokens, componentes y assets):

| Situación | Qué hacer |
|---|---|
| **Rediseño** pedido explícitamente | El look actual es anti-referencia; conserva solo contenido y marca obligatoria |
| **Mundo establecido** (DESIGN.md o sistema coherente en código) | Hereda: no inventes paleta ni tipografía nuevas |
| **Marca incompleta** (logo y un color, sin sistema) | Expande: deriva el sistema a partir de lo que existe |
| **Mundo sembrado** (DESIGN.md marcado como semilla o una línea de dirección del usuario) | Respétalo como punto de partida y complétalo |
| **Sin autoridad** | Crea el mundo con el usuario (pasos 2–5) |

"Autoridad" es evidencia (archivos, capturas, marca), no el nombre de un archivo.

## 2. Preguntas por modo
Haz 2–3 preguntas relacionadas en un solo mensaje, solo si las respuestas cambian lo que se construye. Nunca preguntes valores de CSS.

- **Persuadir:** ¿quién debe actuar?, ¿qué tiene que creer para hacerlo?, ¿qué prueba tenemos?
- **Operar:** ¿cuál es la tarea más frecuente?, ¿qué información necesita a la vista?, ¿qué estados y volúmenes de datos existen?
- **Leer:** ¿qué pregunta trae el lector?, ¿de dónde viene el contenido?, ¿cómo se orienta en él?
- **Vivir:** ¿qué debe dominar la experiencia?, ¿cuánto se explora?, ¿qué interacción es la protagonista?

Siempre útiles: ¿qué es éxito?, ¿qué no se puede tocar?, ¿qué se sentiría equivocado?

## 3. Cuánto inventar
- **Extender** una superficie existente → sin torneo de conceptos: aplica el sistema.
- **Superficie nueva dentro de un mundo establecido** → deriva 5–7 estructuras posibles (topologías de página) del contenido real, quédate con 2–3 y elige.
- **Mundo nuevo** → paso 4 completo.

## 4. Construir el mundo
1. **Nombra la rutina de la categoría**: describe en una frase cómo se ve la página por defecto de este tipo de producto. Ese es el "surco" del que hay que salir.
2. **Nombra el mecanismo, la escena y el hogar cultural**: qué hace el producto, dónde está físicamente quien lo usa, y qué mundo cultural lo rodea.
3. **Lista 7 sistemas visuales candidatos** sacados del mundo del público (señalética de aeropuerto, etiquetas de vino, partituras, fichas de laboratorio, carteles de lucha libre…). Si más de 3 comparten familia material (todo papel, todo pantalla), sigue buscando hasta abarcar al menos 3 familias.
4. **Convierte 3 en direcciones** con nombre, una frase de concepto, tipografía, estrategia de color y un rasgo de composición. Incluye siempre una "salida estándar" (la categoría bien hecha, sin riesgo) — ofrécela, no la recomiendes.
5. **Juzga con dos ejes**: ¿el público se identifica con esto? ¿el producto se entiende mejor? Las descartadas pueden donar una disciplina (un detalle, una regla) a la ganadora.
6. Si el usuario pide re-tirar dos veces seguidas, pregunta qué cualidad falta antes de generar más.

**Estrategia de color** (elige una):
- **Contenida**: neutros + un acento ≤ 10 % de la superficie. Piso para Operar y Leer.
- **Comprometida**: un color de marca cubre 30–60 % de la superficie.
- **Paleta completa**: 3–4 roles de color con nombre, cada uno con un trabajo.
- **Inmersiva**: la superficie entera es el color (fondo saturado, texto en su tono).

**Claro u oscuro**: escribe una frase sobre la escena física de uso ("lo revisan en la obra a pleno sol", "lo usan de noche en el sofá") y decide desde ahí, nunca desde la categoría.

**Tipografía**: evita por defecto las familias saturadas (ver `anti-slop.md`), salvo razón ajena al gusto (marca, idioma, licencia). Usa `scripts/aurix.py search "<sujeto> tipografía" -d font`.

## 5. Contrato de dirección
Antes de escribir código, fija la dirección en ~150 palabras con seis bloques. Guárdalo en `DESIGN.md` (sección Dirección) o en tu respuesta; **nunca** lo copies en el código, comentarios ni metadatos publicados.

- **TESIS** — la idea en una frase.
- **MUNDO PROPIO** — de qué mundo sale el lenguaje visual y qué lo hace inconfundible.
- **HISTORIA** — qué siente y entiende el visitante del primer segundo al último.
- **PRIMER VIEWPORT** — qué se ve sin hacer scroll y por qué es lo más característico.
- **FORMA** — tipografía, color, composición, el gesto y la regla que lo limita.
- **CIERRE** — "Está terminado cuando…" (condición verificable).

## 6. Construir
- El **primer viewport es una tesis**, no un header con navegación y un párrafo. Demuéstralo mostrando el sujeto funcionando (producto, objeto, dato, imagen real).
- Contenido real y verosímil; si debe ser sintético, márcalo como ejemplo. Verifica que cualquier URL de imagen exista.
- Nada de degradados o vidrio como relleno de assets que faltan.
- Un único momento de movimiento coreografiado.
- Semántica, accesibilidad y responsive desde la primera línea, no al final.
- Genera la base técnica con `scripts/aurix.py system "<sujeto>" --out <dir> --tokens css --preview` y ajústala a la dirección elegida; el generador da tokens con contraste ya verificado, no la dirección.

## 7. Inspeccionar
- Captura cada breakpoint (390/375, 768, 1280, 1440) y cada estado interactivo prometido.
- Comprueba: el primer viewport cabe y comunica; no hay huecos ni etiquetas de ejemplo; cada acción prometida funciona.
- Ejecuta `slop_scan.py` una vez sobre los archivos cambiados (web).
- Anota en 2–3 líneas lo que intentaste y descartaste, para no repetirlo en la siguiente pasada.

## 8. Revisión de cierre
Si puedes lanzar subagentes, pide a uno **fresco** (sin tu contexto) que revise: el pedido, las respuestas del usuario, el contrato de dirección, las capturas y los hallazgos del escáner. Debe devolver exactamente una disposición:
- **recapturar** (las capturas no prueban lo necesario), **reconstruir** (la dirección no se cumple), **corregir** (lista concreta), o **entregar**.
Haz como máximo una ronda de corrección sin supervisión; después, entrega con lo pendiente declarado.

## 9. Documentar
Escribe o actualiza `DESIGN.md` con el mundo construido (ver `product-context.md`). Es lo que garantiza que la siguiente pantalla pertenezca al mismo mundo.
