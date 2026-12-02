#!/usr/bin/env python3
"""Escáner determinista de anti-patrones de UI (solo biblioteca estándar, sin red).

Uso:
  python slop_scan.py <archivo-o-carpeta> [...] [--json] [--ignore r1,r2] [--scope a11y,slop,type,color,layout,motion,perf,copy]
                      [--design DESIGN.md] [--min-severity info|warn|error] [--list-rules]

Archivos: .html .htm .css .scss .sass .less .jsx .tsx .js .ts .vue .svelte .astro
Ignorar una línea: comentario `aurix-ignore: <regla>[, <regla>]` en esa línea o en la anterior.
Ignorar en todo el proyecto: `.aurix/ignore` con una regla por línea (opcional `regla:valor`, p. ej. `overused-font:inter`).
--design compara los colores hex del código con los declarados en DESIGN.md (regla off-token-color).
Código de salida: 0 sin errores/avisos, 2 con hallazgos, 1 si no se pudo escanear.

Los hallazgos son pistas para revisar, no veredictos: si el brief pide el rasgo, justifícalo e ignóralo.
"""
import colorsys
import json
import os
import re
import sys

EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".astro"}
MARKUP = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
STYLE = {".css", ".scss", ".sass", ".less"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".svelte-kit", "out", "coverage", ".turbo", "vendor", ".venv", "venv", "__pycache__"}

OVERUSED_FONTS = {"inter", "roboto", "arial", "helvetica", "helvetica neue", "open sans", "poppins", "montserrat", "lato", "system-ui",
                  "-apple-system", "blinkmacsystemfont", "segoe ui", "raleway", "nunito sans"}
SATURATED_FONTS = {"fraunces", "playfair display", "cormorant", "cormorant garamond", "lora", "crimson pro", "crimson text", "newsreader",
                   "syne", "space grotesk", "space mono", "ibm plex sans", "ibm plex mono", "ibm plex serif", "dm sans", "dm serif display",
                   "outfit", "plus jakarta sans", "instrument sans"}
SYSTEM_DISPLAY = {"impact", "arial black", "comic sans ms", "papyrus"}
CLICHES = ["unlock the power", "next level", "seamless", "supercharge", "revolutioniz", "effortless", "game-changer", "game changer",
           "cutting-edge", "cutting edge", "elevate your", "empower your", "unleash", "skyrocket", "lorem ipsum",
           "desbloquea", "siguiente nivel", "sin esfuerzo", "revoluciona", "potencia tu", "lleva tu", "de vanguardia", "eleva tu"]
STOCK_IMG = re.compile(r"(via\.placeholder\.com|placehold\.co|placekitten|picsum\.photos|source\.unsplash\.com|dummyimage\.com|placeimg)", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF⭐✅❌]")

# id: (severidad, ámbito, descripción, sugerencia)
RULES = {
    # Accesibilidad
    "zoom-disabled": ("error", "a11y", "Zoom del usuario desactivado en viewport", "Quita user-scalable=no / maximum-scale=1"),
    "outline-removed": ("error", "a11y", "Se elimina el outline sin :focus-visible en el archivo", "Añade un estilo :focus-visible visible"),
    "img-no-alt": ("error", "a11y", "<img> sin atributo alt", "alt descriptivo, o alt=\"\" si es decorativa"),
    "div-click": ("error", "a11y", "Elemento no interactivo con onClick/@click", "Usa <button> o <a>, o añade role, tabindex y teclado"),
    "icon-button-no-label": ("error", "a11y", "Botón solo con icono sin nombre accesible", "aria-label en el botón y aria-hidden en el svg"),
    "positive-tabindex": ("error", "a11y", "tabindex positivo rompe el orden de foco", "Usa 0 o -1 y ordena el DOM"),
    "html-no-lang": ("warn", "a11y", "<html> sin atributo lang", "<html lang=\"es\"> (o el idioma real)"),
    "anchor-no-href": ("warn", "a11y", "<a> sin href o con href=\"#\" como botón", "Usa <button> para acciones, <a href> para navegar"),
    "placeholder-label": ("warn", "a11y", "Input con placeholder y sin etiqueta asociada aparente", "<label> visible o aria-label"),
    "no-paste": ("error", "a11y", "Se bloquea pegar en un campo", "Permite pegar (contraseñas, códigos, correos)"),
    "autoplay-sound": ("error", "a11y", "Video/audio con autoplay sin muted", "Añade muted y controles, o quita autoplay"),
    "heading-skip": ("warn", "a11y", "Salto de nivel de encabezado (p. ej. h1 → h3)", "Encabezados en orden sin saltos"),
    "multiple-h1": ("info", "a11y", "Más de un <h1> en el archivo", "Normalmente un h1 por página"),
    "tiny-text": ("warn", "a11y", "Texto menor de 12px", "Mínimo 12px; 16px para cuerpo en móvil"),
    "thin-body": ("warn", "a11y", "Peso tipográfico 100–200 en texto", "Pesos finos solo en display grande"),
    "no-reduced-motion": ("warn", "a11y", "Hay animaciones pero ningún prefers-reduced-motion en lo escaneado", "Añade @media (prefers-reduced-motion: reduce)"),
    "user-select-none": ("info", "a11y", "user-select: none impide copiar texto", "Limítalo a controles, no a contenido"),
    "small-target": ("warn", "a11y", "Control interactivo con altura menor a 32px (objetivo táctil pequeño)", "Objetivo ≥ 44×44px (mínimo WCAG 24px)"),
    "input-type": ("warn", "a11y", "Campo de correo/teléfono con type=text", "type=email / tel para el teclado correcto y autocompletado"),
    "target-blank": ("warn", "perf", "target=_blank sin rel=noopener", "Añade rel=\"noopener noreferrer\""),
    # Slop visual
    "gradient-text": ("warn", "slop", "Texto con degradado (background-clip: text)", "Color sólido y jerarquía tipográfica"),
    "ai-gradient": ("warn", "slop", "Degradado violeta/índigo → azul/rosa típico de UI generada", "Paleta derivada del sujeto, acento sólido"),
    "glow-shadow": ("warn", "slop", "Halo de color sin desplazamiento (glow)", "Profundidad con desplazamiento y tinte, o nada"),
    "side-tab": ("warn", "slop", "Borde de color en un solo lado (barra lateral de tarjeta/alerta)", "Fondo sutil, icono de estado o borde completo"),
    "hard-shadow": ("info", "slop", "Sombra dura desplazada sin blur (neobrutalista)", "Válida solo si el mundo es neobrutalista"),
    "eyebrow-tracking": ("warn", "slop", "Versalitas con tracking amplio (eyebrow sobre titular)", "Quítalo; si hace falta contexto, que sea contenido real"),
    "emoji-icon": ("warn", "slop", "Emoji usado en markup (posible icono)", "Set de iconos SVG coherente"),
    "overused-font": ("warn", "type", "Fuente por defecto sobreusada como familia principal", "Elige por el sujeto, salvo que el brief la fije"),
    "saturated-font": ("info", "type", "Fuente saturada en UI generada por IA", "¿La eligió el sujeto o la inercia? Justifícala o cámbiala"),
    "system-display": ("warn", "type", "Fuente de sistema pesada como display (Impact, Arial Black…)", "Una display con oficio"),
    "uniform-shadow": ("info", "slop", "Sombra gris uniforme rgba(0,0,0,.1)", "Una lógica de elevación con capas y tinte"),
    "glass-blur": ("info", "slop", "backdrop-filter blur (vidrio)", "Solo si hay contenido detrás y la legibilidad se mantiene"),
    "hover-lift": ("info", "slop", "Hover que eleva/escala la tarjeta entera", "Mueve un hijo (icono/flecha) o cambia color"),
    "section-numbers": ("info", "slop", "Numeración 01/02/03 en encabezados", "Numera solo secuencias reales"),
    "stock-image": ("warn", "slop", "Imagen de relleno o stock aleatorio", "Imagen real del producto o del mundo del sujeto"),
    "aos-everywhere": ("warn", "motion", "Animación de revelado repetida en muchas secciones", "Un solo momento coreografiado"),
    # Color
    "pure-black-bg": ("info", "color", "Fondo negro puro #000", "Negro teñido del matiz de la marca (salvo OLED intencional)"),
    "pure-gray-text": ("info", "color", "Gris neutro puro para texto", "Neutros teñidos con el matiz de la marca"),
    "arbitrary-color": ("info", "color", "Color hardcodeado en clase arbitraria de Tailwind", "Usa un token del tema"),
    "off-token-color": ("warn", "color", "Color hex que no está en DESIGN.md", "Usa un token del sistema o añádelo a DESIGN.md"),
    # Layout
    "z-index-war": ("warn", "layout", "z-index desmesurado (≥ 999)", "Escala de capas definida (0/10/20/30/40/50)"),
    "vh-mobile": ("info", "layout", "100vh en altura (salta en móvil)", "Usa 100dvh / min-h-dvh"),
    "important-overuse": ("info", "layout", "Uso intensivo de !important", "Resuelve la especificidad en origen"),
    "input-zoom-ios": ("info", "layout", "Campo con fuente < 16px (iOS hace zoom al enfocar)", "font-size >= 16px en input/select/textarea en movil"),
    "justify-text": ("info", "type", "text-align: justify (ríos en web)", "Alineado a la izquierda"),
    # Movimiento
    "transition-all": ("warn", "motion", "transition: all", "Lista propiedades explícitas (transform, opacity)"),
    "layout-animation": ("warn", "motion", "Anima propiedades de layout (width/height/top/left/margin)", "Anima transform y opacity"),
    "bounce-easing": ("info", "motion", "Easing de rebote/elástico", "ease-out exponencial; rebote solo si el mundo es lúdico"),
    "infinite-animation": ("info", "motion", "Animación infinita (ambiente decorativo)", "Pausa fuera de vista y respeta reduced-motion"),
    "scale-from-zero": ("warn", "motion", "Entrada desde scale(0) (se ve como un salto)", "Empieza en scale(.9-.97) + opacidad"),
    "permanent-will-change": ("info", "perf", "will-change permanente en CSS", "Aplícalo solo durante la animación"),
    # Rendimiento
    "img-no-dimensions": ("info", "perf", "<img> sin width/height (CLS)", "Declara width y height o aspect-ratio"),
    "css-font-import": ("info", "perf", "@import de Google Fonts en CSS (bloquea render)", "<link rel=preconnect> + <link> en el HTML, o self-host"),
    "font-display-missing": ("info", "perf", "@font-face sin font-display", "font-display: swap"),
    # Copy
    "lorem-ipsum": ("warn", "copy", "Texto de relleno lorem ipsum", "Contenido verosímil del sujeto"),
    "marketing-cliche": ("info", "copy", "Frase de marketing genérica", "Di lo que el producto hace, concreto"),
    "generic-cta": ("info", "copy", "Botón con texto genérico (Submit/Enviar/OK/Click aquí)", "Verbo + objeto: «Crear cuenta», «Guardar cambios»"),
}

L = lambda p, f=re.I: re.compile(p, f)
CHECKS = [  # (regla, regex, extensiones o None)
    ("zoom-disabled", L(r"user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0)?\b"), None),
    ("img-no-alt", L(r"<img\b(?![^>]*\balt\s*=)[^>]*>"), MARKUP),
    ("div-click", L(r"<(div|span|li|td|p)\b(?![^>]*\brole\s*=)[^>]*\s(onClick|@click|v-on:click|on:click)\s*="), MARKUP),
    ("positive-tabindex", L(r"tabindex\s*=\s*[\"'{]?\s*[1-9]"), MARKUP),
    ("anchor-no-href", L(r"<a\b(?![^>]*\bhref\s*=)[^>]*>|<a\b[^>]*\bhref\s*=\s*[\"']#[\"']"), MARKUP),
    ("no-paste", L(r"onpaste\s*=\s*[\"']return false|onPaste=\{[^}]*preventDefault|@paste\.prevent"), MARKUP),
    ("autoplay-sound", L(r"<(video|audio)\b(?=[^>]*\bautoplay)(?![^>]*\bmuted)[^>]*>"), MARKUP),
    ("thin-body", L(r"font-weight\s*:\s*(100|200)\b|\bfont-(thin|extralight)\b"), None),
    ("user-select-none", L(r"user-select\s*:\s*none|\bselect-none\b"), None),
    ("input-type", L(r"<input\b(?=[^>]*\b(name|id)\s*=\s*[\"'][^\"']*(email|correo|phone|tel[eé]fono|mobile)[^\"']*[\"'])(?=[^>]*type\s*=\s*[\"']text[\"'])[^>]*>"), MARKUP),
    ("target-blank", L(r"<a\b(?=[^>]*target\s*=\s*[\"']_blank)(?![^>]*rel\s*=\s*[\"'][^\"']*noopener)[^>]*>"), MARKUP),
    ("gradient-text", L(r"background-clip\s*:\s*text|\bbg-clip-text\b"), None),
    ("ai-gradient", L(r"\bfrom-(purple|violet|indigo|fuchsia)-\d+\b[^\"'`]*\b(via|to)-(blue|cyan|pink|sky|indigo|violet)-\d+"), None),
    ("side-tab", L(r"border-(left|right|inline-start|inline-end)\s*:\s*[2-9]\d*px\s+solid|\bborder-[lr]-[2-8]\b[^\"'`]*\bborder-[lr]?-?(\w+)-\d{3}"), None),
    ("hard-shadow", L(r"box-shadow\s*:\s*-?[2-9]\d*px\s+-?[2-9]\d*px\s+0(px)?\s+(?!rgba?\(0,\s*0,\s*0,\s*0?\.\d)"), None),
    ("eyebrow-tracking", L(r"\buppercase\b[^\"'`]*\btracking-(widest|wider|\[0?\.[1-9])|text-transform\s*:\s*uppercase[^}]*letter-spacing\s*:\s*0?\.[1-9]"), None),
    ("uniform-shadow", L(r"rgba\(\s*0\s*,\s*0\s*,\s*0\s*,\s*0?\.1\s*\)"), None),
    ("glass-blur", L(r"backdrop-filter\s*:\s*blur|\bbackdrop-blur(-\w+)?\b"), None),
    ("hover-lift", L(r"\bhover:(-?translate-y-[1-9]|scale-1[0-9][0-9])\b|:hover\s*\{[^}]*transform\s*:\s*(translateY\(-|scale\(1\.[0-9])"), None),
    ("section-numbers", L(r"<h[1-4][^>]*>\s*(<[^>]+>\s*)*0[1-9]\b"), MARKUP),
    ("pure-black-bg", L(r"background(-color)?\s*:\s*(#000\b|#000000\b|black\b)|\bbg-black\b"), None),
    ("pure-gray-text", L(r"(?<![-\w])color\s*:\s*(#(888|999|777|666|aaa|808080|8a8a8a|999999|888888|777777|666666|aaaaaa)\b|gray\b|grey\b)"), None),
    ("arbitrary-color", L(r"\b(?:bg|text|border|from|to|via|fill|stroke|ring|shadow|outline|decoration)-\[#[0-9a-fA-F]{3,8}\]", 0), None),
    ("z-index-war", L(r"z-index\s*:\s*(999|\d{4,})|\bz-\[(999|\d{4,})\]"), None),
    ("vh-mobile", L(r"(min-|max-)?height\s*:\s*100vh|\bh-screen\b|\bmin-h-screen\b"), None),
    ("input-zoom-ios", L(r"<(input|select|textarea)\b[^>]*\btext-(xs|sm|\[(1[0-5]|[0-9])px\])\b|(?<![\w-])(input|select|textarea)\b[^{]*\{[^}]*font-size\s*:\s*(1[0-5]|[0-9])px"), None),
    ("justify-text", L(r"text-align\s*:\s*justify|\btext-justify\b"), None),
    ("transition-all", L(r"transition(-property)?\s*:\s*all\b|\btransition-all\b"), None),
    ("layout-animation", L(r"transition(-property)?\s*:[^;{}]*\b(width|height|top|left|right|bottom|margin[\w-]*|padding[\w-]*)\b"), None),
    ("bounce-easing", L(r"cubic-bezier\(\s*[\d.]+\s*,\s*-?[\d.]+\s*,\s*[\d.]+\s*,\s*(1\.[1-9]|[2-9])|\b(bounce|elastic|easeOutBack|back\.out|elastic\.out)\b|\banimate-bounce\b"), None),
    ("infinite-animation", L(r"animation\s*:[^;]*\binfinite\b|\banimate-(spin|ping|pulse)\b"), None),
    ("scale-from-zero", L(r"scale\(\s*0\s*\)|\bscale-0\b|\bscale\s*:\s*0(?![.\d])"), None),
    ("permanent-will-change", L(r"will-change\s*:\s*(transform|opacity|top|left|contents)"), STYLE),
    ("img-no-dimensions", L(r"<img\b(?![^>]*\b(width|height)\s*=)(?![^>]*\b(fill|layout)\b)[^>]*>"), {".html", ".htm", ".vue", ".svelte", ".astro"}),
    ("css-font-import", L(r"@import\s+url\(\s*[\"']?https://fonts\.googleapis"), STYLE | {".html", ".htm", ".vue", ".svelte", ".astro"}),
    ("stock-image", STOCK_IMG, None),
    ("generic-cta", L(r"<(button|input)\b[^>]*>\s*(submit|enviar|ok|click here|haz clic aqu[ií]|clic aqu[ií]|send)\s*<|type\s*=\s*[\"']submit[\"'][^>]*value\s*=\s*[\"'](submit|enviar|ok)[\"']"), MARKUP),
]

FONT_DECL = L(r"font-family\s*:\s*([^;}\n]+)")
TW_FONT = L(r"fontFamily\s*:\s*\{[^}]*?(sans|display|body|heading|serif)\s*:\s*\[\s*['\"]([^'\"]+)", re.I | re.S)
TW4_FONT = L(r"--font-(sans|display|body|heading|serif)\s*:\s*['\"]?([^'\",;]+)")
GFONT = L(r"fonts\.googleapis\.com/css2?\?[^\"'\s>]*")
GFAM = L(r"family=([A-Za-z0-9+]+)")
NEXT_FONT = L(r"import\s*\{([^}]+)\}\s*from\s*['\"]next/font/google['\"]")
TINY_PX = L(r"font-size\s*:\s*(\d+(?:\.\d+)?)px|\btext-\[(\d+(?:\.\d+)?)px\]")
SMALL_TARGET = L(r"<(button|a|input|select)\b[^>]*class(Name)?\s*=\s*[\"'][^\"']*\bh-(5|6|7)\b")
OUTLINE_NONE = L(r"outline\s*:\s*(none|0)\b|\boutline-none\b")
FOCUS_VISIBLE = L(r"focus-visible|focus:ring|focus:outline-|:focus\s*\{")
ANIM = L(r"@keyframes|\banimation\s*:|\banimate-\w+|\btransition\s*:|\btransition(-\w+)?\b|data-aos|motion\.\w+|gsap\.")
REDUCED = L(r"prefers-reduced-motion|motion-reduce:|motion-safe:|useReducedMotion|reducedMotion")
GRADIENT = L(r"(?:linear|radial|conic)-gradient\(([^;]*)\)")
GLOW = L(r"box-shadow\s*:\s*0(px)?\s+0(px)?\s+\d+px[^;]*?(#[0-9a-fA-F]{3,8}|rgba?\([^)]*\)|hsla?\([^)]*\))")
GLOW_ALT = L(r"shadow-\[0(?:px)?_0(?:px)?_\d+px(?:_\d+px)?_(#[0-9a-fA-F]{3,8}|rgba?\([^\]]*\))|boxShadow\s*:\s*['\"`]0(?:px)?\s+0(?:px)?\s+\d+px[^'\"`]*?(#[0-9a-fA-F]{3,8}|rgba?\([^)]*\))")
HEXC = re.compile(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
INPUT_PH = L(r"<input\b[^>]*\bplaceholder\s*=[^>]*>")
ICON_BTN = L(r"<button\b(?![^>]*aria-label)(?![^>]*title=)[^>]*>\s*(<svg\b|<(\w+)Icon\b|<i\s+class|<[A-Z]\w*\s[^>]*/>\s*</button>)")
HEADING = L(r"<h([1-6])\b")
AOS = L(r"data-aos\s*=|\bclass(Name)?\s*=\s*[\"'][^\"']*\b(fade-up|fade-in-up|animate-fade|reveal-on-scroll|slide-up)\b")
IMPORTANT = re.compile(r"!important")
FONTFACE = L(r"@font-face\s*\{[^}]*\}", re.I | re.S)
IGNORE = L(r"aurix-ignore\s*:\s*([\w,\- ]+)")


def hue(h):
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    return hh * 360, ss, ll


def is_ai_gradient(stops):
    vivid = [hh for hh, s, l in (hue(h) for h in HEXC.findall(stops)) if s > 0.35 and 0.25 < l < 0.8]
    return any(255 <= h <= 300 for h in vivid) and any(190 <= h < 255 or 300 < h <= 345 for h in vivid)


def is_glow(color):
    m = HEXC.search(color)
    if m:
        _, s, l = hue(m.group(1))
        return s > 0.3 and 0.2 < l < 0.85
    m = re.search(r"rgba?\(\s*(\d+)\D+(\d+)\D+(\d+)", color)
    if m:
        r, g, b = (int(x) for x in m.groups())
        return max(r, g, b) - min(r, g, b) > 60
    return False


def files_from(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        elif os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for n in names:
                    if os.path.splitext(n)[1].lower() in EXTS and not n.endswith((".min.css", ".min.js", ".d.ts")):
                        yield os.path.join(root, n)
        else:
            raise FileNotFoundError(p)


def load_project_ignores(paths):
    out = set()
    seen = set()
    for p in paths:
        d = os.path.abspath(p if os.path.isdir(p) else os.path.dirname(p))
        while d and d not in seen:
            seen.add(d)
            f = os.path.join(d, ".aurix", "ignore")
            if os.path.isfile(f):
                with open(f, encoding="utf-8") as fh:
                    out |= {ln.strip().lower() for ln in fh if ln.strip() and not ln.startswith("#")}
                break
            parent = os.path.dirname(d)
            if parent == d:
                break
            d = parent
    return out


def design_colors(path):
    with open(path, encoding="utf-8") as fh:
        return {("#" + (h if len(h) == 6 else "".join(c * 2 for c in h))).lower() for h in HEXC.findall(fh.read())}


def scan_file(path, ignored, scopes, palette):
    ext = os.path.splitext(path)[1].lower()
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    lines = text.splitlines()
    low_text = text.lower()
    out = []

    def skip(rule, i, value=None):
        if RULES[rule][1] not in scopes:
            return True
        if rule in ignored or (value and f"{rule}:{value.lower()}" in ignored):
            return True
        for j in (i, i - 1):
            if 0 <= j < len(lines):
                m = IGNORE.search(lines[j])
                if m and rule in re.findall(r"\w[\w-]*\w", m.group(1)):
                    return True
        return False

    def add(rule, i, snippet, value=None):
        if not skip(rule, i, value):
            sev, scope, msg, fix = RULES[rule]
            out.append({"rule": rule, "severity": sev, "scope": scope, "file": path, "line": i + 1,
                        "message": msg + (f" ({value})" if value else ""), "fix": fix, "snippet": snippet.strip()[:140]})

    def font_check(name, i, line):
        n = name.strip().strip("'\"").lower()
        if n.startswith("var("):
            return
        if n in OVERUSED_FONTS:
            add("overused-font", i, line, n)
        elif n in SATURATED_FONTS:
            add("saturated-font", i, line, n)
        elif n in SYSTEM_DISPLAY:
            add("system-display", i, line, n)

    has_focus_visible = bool(FOCUS_VISIBLE.search(text))
    has_label = "<label" in low_text or "aria-labelledby" in low_text
    last_h, h1s, aos = 0, 0, 0
    important = len(IMPORTANT.findall(text))
    for i, line in enumerate(lines):
        for rule, rx, only in CHECKS:
            if only and ext not in only:
                continue
            if rx.search(line):
                add(rule, i, line)
        if not has_focus_visible and OUTLINE_NONE.search(line):
            add("outline-removed", i, line)
        for m in TINY_PX.finditer(line):
            if float(m.group(1) or m.group(2)) < 12:
                add("tiny-text", i, line)
                break
        for m in FONT_DECL.finditer(line):
            font_check(m.group(1).split(",")[0], i, line)
        for m in TW4_FONT.finditer(line):
            font_check(m.group(2), i, line)
        for m in GFONT.finditer(line):
            for fam in GFAM.findall(m.group(0)):
                font_check(fam.replace("+", " "), i, line)
        for m in NEXT_FONT.finditer(line):
            for fam in m.group(1).split(","):
                font_check(fam.strip().replace("_", " "), i, line)
        for m in GRADIENT.finditer(line):
            if is_ai_gradient(m.group(1)):
                add("ai-gradient", i, line)
        glow = any(is_glow(m.group(3)) for m in GLOW.finditer(line)) or \
            any(is_glow(m.group(1) or m.group(2)) for m in GLOW_ALT.finditer(line))
        if glow:
            add("glow-shadow", i, line)
        low = line.lower()
        for c in CLICHES:
            if c in low:
                add("lorem-ipsum" if c == "lorem ipsum" else "marketing-cliche", i, line)
                break
        if ext in MARKUP:
            stripped = line.strip()
            if EMOJI.search(line) and not stripped.startswith(("//", "/*", "*", "<!--", "{/*")):
                add("emoji-icon", i, line)
            for m in INPUT_PH.finditer(line):
                tag = m.group(0)
                exempt = re.search(r"aria-label|type\s*=\s*['\"]?(hidden|submit|button)", tag, re.I)
                linked = has_label and re.search(r"\bid\s*=", tag)
                if not exempt and not linked:
                    add("placeholder-label", i, line)
            if ICON_BTN.search(line):
                add("icon-button-no-label", i, line)
            if SMALL_TARGET.search(line):
                add("small-target", i, line)
            for m in HEADING.finditer(line):
                lvl = int(m.group(1))
                if lvl == 1:
                    h1s += 1
                if last_h and lvl > last_h + 1:
                    add("heading-skip", i, line, f"h{last_h}→h{lvl}")
                last_h = lvl
            if AOS.search(line):
                aos += 1
                if aos == 4:
                    add("aos-everywhere", i, line)
        if palette is not None and (ext in STYLE or ext in MARKUP):
            for h in HEXC.findall(line):
                full = ("#" + (h if len(h) == 6 else "".join(c * 2 for c in h))).lower()
                if full not in palette and full not in ("#ffffff", "#000000"):
                    add("off-token-color", i, line, full)
                    break
    if ext in (".html", ".htm") and re.search(r"<html\b(?![^>]*\blang\s*=)", text, re.I):
        add("html-no-lang", 0, "<html>")
    if h1s > 1:
        add("multiple-h1", 0, f"{h1s} h1")
    if important >= 10:
        add("important-overuse", 0, f"{important} usos de !important")
    for m in FONTFACE.finditer(text):
        if "font-display" not in m.group(0).lower():
            add("font-display-missing", text[:m.start()].count("\n"), m.group(0).splitlines()[0])
    for m in TW_FONT.finditer(text):
        font_check(m.group(2), text[:m.start()].count("\n"), m.group(0).splitlines()[0])
    return out, bool(ANIM.search(text)), bool(REDUCED.search(text))


def main(argv):
    if "--list-rules" in argv:
        for rid, (sev, scope, msg, fix) in RULES.items():
            print(f"{rid:<24} {sev:<6} {scope:<7} {msg} → {fix}")
        print(f"\n{len(RULES)} reglas")
        return 0
    as_json = "--json" in argv
    ignored, paths, scopes, design, min_sev = set(), [], {"a11y", "slop", "type", "color", "layout", "motion", "perf", "copy"}, None, "info"
    it = iter(argv)
    for a in it:
        if a == "--ignore":
            ignored |= {r.strip().lower() for r in next(it, "").split(",") if r.strip()}
        elif a == "--scope":
            scopes = {s.strip() for s in next(it, "").split(",") if s.strip()}
        elif a == "--design":
            design = next(it, None)
        elif a == "--min-severity":
            min_sev = next(it, "info")
        elif not a.startswith("--"):
            paths.append(a)
    if not paths:
        print(__doc__)
        return 1
    ignored |= load_project_ignores(paths)
    palette = None
    if design:
        try:
            palette = design_colors(design)
        except OSError:
            print(f"error: no se pudo leer {design}", file=sys.stderr)
            return 1

    findings, any_anim, any_reduced, count = [], False, False, 0
    try:
        for fp in files_from(paths):
            count += 1
            f, anim, red = scan_file(fp, ignored, scopes, palette)
            findings += f
            any_anim |= anim
            any_reduced |= red
    except FileNotFoundError as e:
        print(f"error: no existe {e}", file=sys.stderr)
        return 1
    if count == 0:
        print("error: no se encontraron archivos escaneables", file=sys.stderr)
        return 1
    if any_anim and not any_reduced and "no-reduced-motion" not in ignored and "a11y" in scopes:
        findings.append({"rule": "no-reduced-motion", "severity": "warn", "scope": "a11y", "file": "(global)", "line": 0,
                         "message": RULES["no-reduced-motion"][2], "fix": RULES["no-reduced-motion"][3], "snippet": ""})

    order = {"error": 0, "warn": 1, "info": 2}
    findings = [x for x in findings if order[x["severity"]] <= order.get(min_sev, 2)]
    findings.sort(key=lambda x: (order[x["severity"]], x["file"], x["line"]))
    if as_json:
        print(json.dumps({"files_scanned": count, "findings": findings}, ensure_ascii=False, indent=2))
    else:
        icon = {"error": "✗", "warn": "!", "info": "·"}
        for x in findings:
            loc = f"{x['file']}:{x['line']}" if x["line"] else x["file"]
            print(f"{icon[x['severity']]} [{x['severity']}] {x['rule']}  {loc}\n    {x['message']} → {x['fix']}")
            if x["snippet"]:
                print(f"    | {x['snippet']}")
        tally = {s: sum(1 for x in findings if x["severity"] == s) for s in order}
        print(f"\n{count} archivo(s) · {tally['error']} error · {tally['warn']} aviso · {tally['info']} info")
    return 2 if any(x["severity"] in ("error", "warn") for x in findings) else 0


if __name__ == "__main__":
    for st in (sys.stdout, sys.stderr):
        if hasattr(st, "reconfigure"):
            st.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
