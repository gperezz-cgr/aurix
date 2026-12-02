# Aurix

**Dirección de diseño y desarrollo frontend de nivel estudio para agentes de código.**
Una skill para **Claude Code** y **Codex** que diseña como directora de arte y programa como la senior más pragmática del equipo: cada decisión visual nace del mundo del producto, cada línea de código es la mínima que resuelve el problema completo, y nada se da por terminado sin evidencia.

> Aurix lleva ese nombre en honor a Aurora. ✦

---

## Qué hace

- **Dirección de arte anclada en el sujeto.** Antes de escribir código define un contrato de dirección (tesis, mundo propio, primer viewport, forma, criterio de cierre). Así se aleja del "promedio" que producen los modelos.
- **Generador de design system.** A partir de una frase ("bodega de vinos boutique") genera `DESIGN.md`, tokens CSS y JSON (formato W3C) y una vista previa HTML. La paleta sale en claro y oscuro, con el contraste WCAG verificado.
- **Catálogos propios.** 118 tipos de producto, 44 estilos, 65 pares tipográficos (con los más repetidos marcados), 26 patrones de landing, 21 tipos de gráfico, 16 recetas de movimiento y 38 necesidades cubiertas por librerías de UI.
- **31 comandos** para cada momento del trabajo: crear, criticar, auditar, pulir, animar, gestos, nativo, estresar, aprender, variantes y más.
- **Escáner anti "AI slop" y de accesibilidad** con 59 reglas deterministas: degradados violeta, fuentes saturadas, `transition: all`, zoom bloqueado, inputs sin etiqueta, entradas desde `scale(0)` y más.
- **Crítica con método.** Dos evaluaciones separadas, 10 heurísticas puntuadas sobre 40, carga cognitiva, 5 personas y prioridades P0–P3, con historial en `.aurix/critique/`.
- **Movimiento con criterio.** Decide si animar según la frecuencia de uso, coreografía de varios elementos, vocabulario, rendimiento a 60 fps y revisión que termina en aprobar o bloquear.
- **Código mínimo y verificación.** Reutiliza lo que ya hay, nunca recorta accesibilidad y entrega siempre con un pie que dice qué no se verificó.
- **Sin dependencias.** Los scripts usan solo la biblioteca estándar de Python y no acceden a la red.

---

## Requisitos

- [Claude Code](https://claude.com/claude-code) y/o [Codex](https://developers.openai.com/codex).
- Python 3.8 o superior para los scripts (en Windows sirve `py -3` si `python` no está en el PATH).

---

## Instalación

### Opción 1 — Plugin de Claude Code (recomendada para Claude)

```text
/plugin marketplace add gperezz-cgr/aurix
/plugin install aurix@aurix
```

Instala la skill y el subagente. Para actualizar: `/plugin marketplace update aurix`.

### Opción 2 — Instalador (Claude Code y/o Codex)

Clona el repositorio y ejecuta el instalador.

**Windows (PowerShell):**
```powershell
git clone https://github.com/gperezz-cgr/aurix.git
cd aurix
./install.ps1            # Claude Code y Codex
./install.ps1 -Target claude
./install.ps1 -Target codex
./install.ps1 -Link      # enlaza en vez de copiar (para desarrollar la skill)
```
Si PowerShell bloquea el script por la política de ejecución: `powershell -ExecutionPolicy Bypass -File install.ps1`.

**macOS / Linux:**
```bash
git clone https://github.com/gperezz-cgr/aurix.git
cd aurix
./install.sh             # Claude Code y Codex
./install.sh --target claude
./install.sh --target codex
./install.sh --link      # enlace simbólico en vez de copia
```

Qué instala:
| Destino | Ruta |
|---|---|
| Skill para Claude Code | `~/.claude/skills/aurix/` |
| Subagente `@aurix` para Claude Code | `~/.claude/agents/aurix.md` |
| Skill para Codex | `~/.codex/skills/aurix/` (o `$CODEX_HOME/skills/aurix/`) |

El instalador no sobrescribe nada sin avisar. Usa `-Force` / `--force` para reemplazar una instalación existente.

### Opción 3 — Codex con su instalador de skills

Dentro de Codex:
```text
$skill-installer instala https://github.com/gperezz-cgr/aurix/tree/main/skills/aurix
```

### Opción 4 — Manual

Copia `skills/aurix/` a `~/.claude/skills/aurix/` o a `~/.codex/skills/aurix/`, y `agents/aurix.md` a `~/.claude/agents/`. Reinicia el agente.

---

## Uso

| Agente | Cómo invocarla |
|---|---|
| Claude Code (instalada con el script) | `/aurix …` o `@aurix …` |
| Claude Code (instalada como plugin) | `/aurix:aurix …` (o `/aurix` si no choca con otra skill) y el subagente `@agent-aurix:aurix …` |
| Codex | `$aurix …` o elegirla en `/skills` |

Además se activa sola cuando pides algo de interfaz ("esto se ve feo", "hazme la página de precios", "arregla el móvil").

**Sin argumentos**, `/aurix` revisa tu proyecto (stack, `PRODUCT.md` / `DESIGN.md`, la última crítica) y te recomienda 2–3 comandos con su porqué.

**Con un comando**, la primera palabra lo elige (acepta español o inglés):

```text
/aurix crear landing para una bodega de vinos boutique en el Valle del Maule
/aurix criticar src/app/page.tsx
/aurix variantes hero 3
/aurix animar revisar
```

Encuentras más ejemplos listos para copiar en **[PROMPTS.md](PROMPTS.md)**.

### Comandos

| Comando (alias en inglés) | Para qué |
|---|---|
| `crear` (craft, new) | Superficie o producto nuevo, con dirección propia |
| `forma` (shape) | Solo descubrimiento: brief de 7 partes, sin código |
| `contexto` (init) | Escribir `PRODUCT.md` (sujeto, audiencia, principios) |
| `sistema` (system) | Generar design system, tokens y vista previa |
| `documentar` (document) | Escribir `DESIGN.md` a partir del código existente |
| `extraer` (extract) | Consolidar patrones repetidos en el sistema |
| `criticar` (critique) | Juicio de diseño puntuado, P0–P3, personas |
| `auditar` (audit) | Auditoría técnica /20: accesibilidad, rendimiento, theming, responsive |
| `pulir` (polish) | Pasada final antes de publicar |
| `audaz` · `sereno` · `destilar` | Subir, bajar o reducir la intensidad visual |
| `endurecer` (harden) | Errores, i18n, casos límite |
| `onboarding` · `deleite` · `overdrive` | Primer uso · personalidad · lo nunca visto |
| `animar` (animate) | Movimiento con propósito. Submodos: `oportunidades`, `quitar`, `revisar`, `plan` |
| `gestos` (gestures) | Arrastrar, deslizar, hojas, cajones, tarjetas descartables |
| `nativo` (mobile-native) | Que una web táctil se sienta app nativa |
| `colorear` (colorize) | Color estratégico |
| `tipografia` (typeset) | Jerarquía y fuentes |
| `layout` | Espacio, ritmo, grid, profundidad |
| `adaptar` (adapt) | Dispositivos, pantallas, plataformas nativas |
| `optimizar` (optimize) | Rendimiento de UI |
| `clarificar` (clarify) | Textos de interfaz |
| `variantes` (generate, prototype) | 3–8 opciones de un elemento con selector de prototipo |
| `estresar` (break, stress) | Romper la UI con datos del peor caso |
| `aprender` (learn) | Convertir tus correcciones en reglas de gusto persistentes |
| `librerias` (libs) | Elegir librería, o decidir que no hace falta ninguna |
| `fundamentos` (foundations) | Checklist de lanzamiento (404, OG, legales…) |
| `buscar` (search) | Consultar los catálogos |

### Recetas

- **Construir algo nuevo:** `crear` → `variantes` → `estresar` → `animar revisar` → `pulir`
- **Mejorar lo existente:** `criticar` → `animar quitar` → `pulir` → `aprender`
- **Llevarlo al móvil:** `adaptar` → `nativo` → `gestos` → `estresar`

### Modos y diales

- **Intensidad:** `ligera` · `normal` (por defecto) · `ultra`. Con `ultra` cuestiona el brief antes de construir.
- **Diales 1–10:** `variación` (convencional ↔ experimental), `movimiento` (estático ↔ coreografiado), `densidad` (aireado ↔ denso).

```text
/aurix crear dashboard de logística, intensidad ultra, densidad 8, movimiento 3
```

---

## Scripts (también funcionan sin el agente)

Desde la carpeta de la skill (`~/.claude/skills/aurix` o `~/.codex/skills/aurix`):

```bash
# Estado del proyecto y comandos recomendados
python scripts/aurix.py context .

# Generar un design system completo con vista previa
python scripts/aurix.py system "bodega de vinos boutique" -p "Viña Sur" --out ./design --tokens both --preview

# Consultar catálogos (producto, estilo, fuente, landing, gráfico, movimiento, librería)
python scripts/aurix.py search "tipografía para una revista de arquitectura" -d font
python scripts/aurix.py search "librería para reordenar un kanban"

# Datos del peor caso para probar la UI
python scripts/aurix.py stress --fields name,price,date

# Evolución de las críticas guardadas
python scripts/aurix.py trend

# Escáner anti-slop y accesibilidad (código de salida 2 si hay hallazgos)
python scripts/slop_scan.py src/ --design DESIGN.md
python scripts/slop_scan.py --list-rules

# Contraste WCAG
python scripts/contrast.py --matrix "#FAF7F2" "#1C1917" "#9A3412"
```

---

## Archivos que Aurix crea en tu proyecto

| Archivo | Para qué |
|---|---|
| `PRODUCT.md` | Sujeto, audiencia, trabajo principal, principios y anti-referencias |
| `DESIGN.md` | Memoria de diseño: dirección, tokens, componentes, reglas de gusto y decisiones |
| `.aurix/critique/` | Instantáneas de cada crítica, para ver la evolución |
| `.aurix/ignore` | Reglas del escáner ignoradas en el proyecto (con justificación) |

Versiona `PRODUCT.md`, `DESIGN.md` y `.aurix/ignore`. Aurix los lee al empezar cada sesión.

---

## Hook opcional de escaneo automático

`scripts/hook_scan.py` revisa cada archivo de UI que edite el agente y le devuelve los hallazgos como contexto. Funciona con las ediciones de Claude Code y con los parches de Codex, y nunca bloquea una edición. Las instrucciones para instalarlo en Claude Code (`settings.json`) y en Codex (`hooks.json`) están en [`skills/aurix/references/hooks.md`](skills/aurix/references/hooks.md). Para desactivarlo un momento: `AURIX_HOOK_DISABLED=1`.

---

## Estructura del repositorio

```text
aurix/
├── .claude-plugin/        # manifiesto de plugin y marketplace de Claude Code
├── agents/aurix.md        # subagente @aurix para Claude Code
├── skills/aurix/          # la skill (lo que se instala)
│   ├── SKILL.md           # enrutado, leyes y fases
│   ├── agents/openai.yaml # metadatos para Codex
│   ├── references/        # 25 guías: crear, color, tipografía, movimiento, gestos, crítica…
│   ├── data/              # catálogos CSV
│   ├── scripts/           # aurix.py, slop_scan.py, contrast.py, hook_scan.py
│   └── assets/            # plantilla de DESIGN.md
├── install.ps1 · install.sh
├── PROMPTS.md             # prompts útiles listos para copiar
└── CHANGELOG.md
```

---

## Actualizar y desinstalar

- **Plugin:** `/plugin marketplace update aurix` · `/plugin uninstall aurix@aurix`.
- **Instalador:** `git pull` y vuelve a ejecutar `./install.ps1 -Force` (o `./install.sh --force`). Si instalaste con `-Link`, basta con `git pull`.
- **Desinstalar:** `./install.ps1 -Uninstall` o `./install.sh --uninstall`.

---

## Solución de problemas

| Problema | Solución |
|---|---|
| `/aurix` no aparece | Reinicia Claude Code o Codex después de instalar. Revisa que exista `~/.claude/skills/aurix/SKILL.md`. |
| `python` no se reconoce (Windows) | Usa `py -3`; Aurix también lo hace de forma automática. |
| Con el plugin, `/aurix` no funciona | Las skills de plugin llevan prefijo: `/aurix:aurix`. No instales el plugin y el script a la vez: los nombres chocan. |
| El validador de Codex avisa por `argument-hint` | Es un campo de Claude Code (muestra la ayuda al escribir `/aurix`). Codex lo tolera sin problema. |
| El escáner marca algo que es intencional | Coméntalo con `aurix-ignore: <regla>` y una razón, o agrégalo a `.aurix/ignore`. |

---

## Inspiración y créditos

Aurix reúne ideas de estas skills y recursos. Todo el texto, los catálogos y los scripts de este repositorio están escritos desde cero; no copia contenido de ellos:

- [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) — catálogos y generador de sistemas de diseño
- [impeccable](https://github.com/pbakaus/impeccable) — comandos de diseño, crítica y anti-patrones
- [frontend-design](https://github.com/anthropics/skills) de Anthropic — diseño con dirección y audacia concentrada
- [ponytail](https://github.com/dietrichgebert/ponytail) — código mínimo y honesto
- [superpowers](https://github.com/obra/superpowers) — fases con compuertas y verificación con evidencia
- [aiforui.dev](https://aiforui.dev/skills) — oficio de movimiento, gestos, pruebas con datos extremos y aprendizaje de gusto

---

## Licencia

[MIT](LICENSE).
