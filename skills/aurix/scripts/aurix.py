#!/usr/bin/env python3
"""Aurix CLI — inteligencia de diseño local (solo biblioteca estándar, sin red).

Subcomandos:
  search  <consulta> [-d dominio] [-n 3] [--json]
          Busca en los catálogos. Dominios: product, style, font, landing, chart, motion (auto si se omite).
  system  <consulta> [-p nombre] [--product id] [--style id] [--fonts id] [--mode auto|light|dark]
          [--variance 1-10] [--motion 1-10] [--density 1-10] [--out DIR] [--page NOMBRE]
          [--tokens css|dtcg|both] [--preview] [--force] [--json]
          Genera un design system completo (DESIGN.md + tokens + preview.html) con contraste verificado.
  context [ruta] [--json]
          Lee el proyecto y devuelve señales para el enrutado de /aurix sin argumentos.
  trend   [ruta] [-n 5]
          Historial de críticas guardadas en .aurix/critique/.

Los resultados son recomendaciones: el brief del usuario y las reglas del repo siempre ganan.
"""
import argparse
import colorsys
import csv
import datetime as dt
import json
import math
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data")

DOMAINS = {
    "product": ("products.csv", ["id", "product", "keywords", "considerations"]),
    "style": ("styles.csv", ["id", "name", "keywords", "best_for"]),
    "font": ("fonts.csv", ["id", "name", "heading", "body", "mood", "best_for", "scripts"]),
    "landing": ("landing.csv", ["id", "name", "keywords"]),
    "chart": ("charts.csv", ["id", "data", "keywords", "best"]),
    "motion": ("motion.csv", ["id", "category", "keywords", "tier"]),
    "library": ("libraries.csv", ["id", "need", "keywords", "library", "stack"]),
}
DOMAIN_HINTS = {
    "font": "fuente fuentes tipografia tipografica font fonts typeface serif sans pairing par emparejamiento",
    "chart": "grafico graficos chart charts visualizacion datos eje barras lineas pie torta dispersion comparar comparacion region regiones tendencia distribucion proporcion porcentaje embudo meta serie correlacion jerarquia flujo anomalias pronostico ranking",
    "motion": "animacion animaciones motion transicion hover scroll easing duracion microinteraccion",
    "landing": "landing pagina de aterrizaje secciones hero cta estructura conversion",
    "style": "estilo estilos estetica look aesthetic brutalista minimal glass neumorfismo editorial suizo",
    "library": "libreria librerias biblioteca library libraries paquete paquetes dependencia npm instalar package",
}
STOP = set("de la el los las un una y o en para con por del al que a the of and for with to in on an app web sitio pagina".split())
SYN = {
    "shop": "tienda", "store": "tienda", "clinic": "clinica", "doctor": "medico", "health": "salud",
    "restaurant": "restaurante", "bank": "banco", "banking": "banca", "docs": "documentacion",
    "documentation": "documentacion", "game": "juego", "games": "juego", "school": "educacion",
    "learning": "aprender", "course": "curso", "news": "noticias", "travel": "viajes", "fashion": "moda",
    "luxury": "lujo", "wine": "vino", "coffee": "cafe", "bakery": "panaderia", "law": "legal", "lawyer": "abogados",
    "insurance": "seguros", "realestate": "inmobiliaria", "property": "propiedades", "event": "evento",
    "events": "evento", "music": "musica", "video": "video", "dashboard": "dashboard", "analytics": "analitica",
    "finance": "finanzas", "crypto": "cripto", "ai": "ia", "chatbot": "chatbot", "devtool": "dev",
    "developer": "desarrolladores", "government": "gobierno", "nonprofit": "ong", "charity": "ong",
    "museum": "museo", "hotel": "hotel", "fitness": "fitness", "gym": "gimnasio", "pet": "mascotas",
    "pets": "mascotas", "kids": "ninos", "children": "ninos", "dark": "oscuro", "night": "noche",
    "portfolio": "portafolio", "agency": "agencia", "blog": "blog", "magazine": "revista", "podcast": "podcast",
    "booking": "reservas", "calendar": "calendario", "notes": "notas", "chat": "chat", "weather": "clima",
    "map": "mapas", "maps": "mapas", "logistics": "logistica", "shipping": "envios", "farm": "granja",
    "construction": "construccion", "car": "autos", "cars": "autos", "flowers": "flores", "spa": "spa",
    "wedding": "boda", "conference": "conferencia", "tickets": "entradas", "jobs": "empleo", "crm": "crm",
    "inventory": "inventario", "admin": "admin", "forms": "formularios", "survey": "encuestas",
    "landing": "landing", "pricing": "precios", "saas": "saas", "ecommerce": "ecommerce",
}


# ---------------------------------------------------------------- utilidades de texto y búsqueda
def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def tokens(s):
    out = []
    for t in re.split(r"[^a-z0-9]+", norm(s)):
        if len(t) < 2 or t in STOP:
            continue
        out.append(SYN.get(t, t))
    return out


def load(domain):
    fname, _ = DOMAINS[domain]
    with open(os.path.join(DATA, fname), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def bm25(rows, fields, query, k1=1.5, b=0.75):
    docs = [tokens(" ".join(r.get(f, "") for f in fields)) for r in rows]
    n = len(docs)
    avg = sum(len(d) for d in docs) / max(n, 1)
    q = tokens(query)
    df = {t: sum(1 for d in docs if t in d) for t in set(q)}
    scores = []
    for r, d in zip(rows, docs):
        s = 0.0
        for t in q:
            tf = d.count(t)
            if not tf:
                # coincidencia parcial (prefijo de 5+) para plurales y variantes
                tf = sum(1 for w in d if len(t) >= 5 and (w.startswith(t[:5]) or t.startswith(w[:5]))) * 0.5
                if not tf:
                    continue
            idf = math.log((n - df.get(t, 0) + 0.5) / (df.get(t, 0) + 0.5) + 1)
            s += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * len(d) / avg))
        if norm(query).strip() == norm(r.get("id", "")):
            s += 100
        scores.append((s, r))
    scores.sort(key=lambda x: -x[0])
    return scores


def detect_domain(query):
    q = set(tokens(query))
    if q & set(tokens("libreria librerias biblioteca library libraries paquete npm dependencia")):
        return "library"  # pedir una librería es una señal inequívoca
    best, score = "product", 0
    for dom, hint in DOMAIN_HINTS.items():
        s = len(q & set(tokens(hint)))
        if s > score:
            best, score = dom, s
    if best != "product" and score == 1:  # una sola pista débil: gana el producto si coincide claramente
        top = bm25(load("product"), DOMAINS["product"][1], query)[0][0]
        if top > 4:
            return "product"
    return best


# ---------------------------------------------------------------- color (sRGB <-> OKLCH)
def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#" + "".join(f"{round(max(0, min(1, c)) * 255):02X}" for c in rgb)


def _lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _gam(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055


def to_oklch(h):
    r, g, b = (_lin(c) for c in hex_to_rgb(h))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (x ** (1 / 3) if x >= 0 else -((-x) ** (1 / 3)) for x in (l, m, s))
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    A = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    B = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(A, B), math.degrees(math.atan2(B, A)) % 360


def _oklch_rgb(L, C, H):
    A, B = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l = (L + 0.3963377774 * A + 0.2158037573 * B) ** 3
    m = (L - 0.1055613458 * A - 0.0638541728 * B) ** 3
    s = (L - 0.0894841775 * A - 1.2914855480 * B) ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    b = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return r, g, b


def from_oklch(L, C, H):
    L = max(0.0, min(1.0, L))
    for _ in range(40):  # reduce croma hasta entrar en gamut
        r, g, b = _oklch_rgb(L, C, H)
        if all(-0.0005 <= x <= 1.0005 for x in (r, g, b)):
            break
        C *= 0.92
    return rgb_to_hex(tuple(_gam(max(0, min(1, x))) for x in _oklch_rgb(L, C, H)))


def lum(h):
    r, g, b = (_lin(c) for c in hex_to_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def mix(a, b, t):
    ra, rb = hex_to_rgb(a), hex_to_rgb(b)
    return rgb_to_hex(tuple(x + (y - x) * t for x, y in zip(ra, rb)))


def shift_l(h, d):
    L, C, H = to_oklch(h)
    return from_oklch(L + d, C, H)


def ensure(color, against, target):
    """Ajusta la luminosidad de `color` (manteniendo matiz) hasta alcanzar `target` contra `against`."""
    if contrast(color, against) >= target:
        return color
    L, C, H = to_oklch(color)
    step = -0.01 if lum(against) > 0.18 else 0.01
    for _ in range(100):
        L += step
        cand = from_oklch(L, C, H)
        if contrast(cand, against) >= target or L <= 0 or L >= 1:
            return cand
    return color


def on_color(bg, ink, light="#FFFFFF"):
    """Blanco o tinta oscura (la más oscura disponible), lo que contraste más sobre `bg`."""
    dark = ink if lum(ink) < 0.18 else from_oklch(0.18, 0.02, to_oklch(ink)[2])
    return light if contrast(light, bg) >= contrast(dark, bg) else dark


def build_palette(primary, accent, bg, fg):
    """Paleta semántica completa a partir de 4 semillas. Todos los pares de texto quedan ≥ 4.5:1."""
    p = {"background": bg, "foreground": ensure(fg, bg, 7.0)}
    p["surface"] = mix(bg, fg, 0.035)
    p["surface-2"] = mix(bg, fg, 0.07)
    p["muted-foreground"] = ensure(mix(fg, bg, 0.38), bg, 4.5)
    p["border"] = mix(bg, fg, 0.13)
    p["border-strong"] = ensure(mix(bg, fg, 0.3), bg, 3.0)
    prim = ensure(primary, bg, 3.0)
    onp = on_color(prim, p["foreground"])
    if contrast(onp, prim) < 4.5:
        prim = ensure(prim, onp, 4.5)
    p["primary"], p["on-primary"] = prim, onp
    p["primary-hover"] = shift_l(prim, -0.06 if lum(bg) > 0.18 else 0.06)
    p["primary-text"] = ensure(prim, bg, 4.5)
    p["accent"] = accent
    p["on-accent"] = on_color(accent, p["foreground"])
    if contrast(p["on-accent"], accent) < 4.5:
        p["accent"] = ensure(accent, p["on-accent"], 4.5)
    p["ring"] = ensure(prim, bg, 3.0)
    p["selection"] = mix(bg, prim, 0.22)
    _, _, hb = to_oklch(fg)
    for name, hue in (("success", 150), ("warning", 70), ("danger", 27), ("info", 245)):
        base = from_oklch(0.55 if lum(bg) > 0.18 else 0.78, 0.14, hue)
        p[name] = ensure(base, bg, 4.5)
        p[f"{name}-surface"] = mix(bg, p[name], 0.12)
    return p


def dark_from_light(pal):
    _, _, h = to_oklch(pal["primary"])
    bg = from_oklch(0.17, 0.012, h)
    fg = from_oklch(0.94, 0.008, h)
    L, C, H = to_oklch(pal["primary"])
    prim = from_oklch(max(L, 0.70), C * 0.9, H)
    L2, C2, H2 = to_oklch(pal["accent"])
    acc = from_oklch(max(L2, 0.72), C2 * 0.9, H2)
    d = build_palette(prim, acc, bg, fg)
    d["surface"], d["surface-2"] = from_oklch(0.205, 0.014, h), from_oklch(0.245, 0.016, h)
    return d


def light_from_dark(pal):
    _, _, h = to_oklch(pal["primary"])
    bg, fg = from_oklch(0.985, 0.006, h), from_oklch(0.2, 0.015, h)
    L, C, H = to_oklch(pal["primary"])
    prim = from_oklch(min(L, 0.55), C, H)
    L2, C2, H2 = to_oklch(pal["accent"])
    return build_palette(prim, from_oklch(min(L2, 0.6), C2, H2), bg, fg)


# ---------------------------------------------------------------- reglas de sistema
RADIUS = {"brutalist": 0, "swiss": 2, "editorial": 2, "academic": 0, "eink-paper": 2, "terminal": 2,
          "industrial-utility": 2, "luxury": 0, "monochrome": 2, "art-deco": 0, "bauhaus": 0,
          "neobrutalist": 10, "clay": 24, "playful": 16, "hand-drawn": 12, "organic": 20,
          "material3": 12, "hig-native": 12, "fluent": 6, "glass": 18, "spatial-ui": 20, "pixel": 0}
SHADOW = {"swiss": "border", "editorial": "border", "brutalist": "border", "academic": "border",
          "eink-paper": "none", "luxury": "none", "monochrome": "border", "terminal": "border",
          "neobrutalist": "hard", "pixel": "hard", "neumorph": "neumorph"}
MODE_RATIO = {"operar": 1.2, "leer": 1.25, "persuadir": 1.333, "vivir": 1.414}
DENSITY = {
    "aireado": [4, 8, 16, 24, 40, 64, 96, 144],
    "estándar": [4, 8, 12, 16, 24, 32, 48, 64],
    "denso": [2, 4, 8, 12, 16, 20, 24, 32],
}
CHECKLIST = [
    "Contraste medido: texto ≥ 4.5:1, texto grande y componentes ≥ 3:1 (scripts/contrast.py)",
    "Foco visible (:focus-visible) en todo lo interactivo; orden de tabulación lógico",
    "Estados completos: hover, focus, active, disabled, loading, vacío, error, éxito",
    "Objetivos táctiles ≥ 44×44 px; nada depende solo de hover",
    "prefers-reduced-motion respetado; se anima solo transform/opacity",
    "Responsive verificado a 375 / 768 / 1280 / 1440 px sin scroll horizontal",
    "Iconos SVG de un solo set y grosor; nada de emoji como icono",
    "Contenido real del sujeto: sin lorem ipsum ni testimonios inventados",
    "scripts/slop_scan.py sin errores ni avisos sin justificar",
]


def tier(n):
    return "sutil" if n <= 3 else ("estándar" if n <= 7 else "complejo")


def by_id(rows, i):
    return next((r for r in rows if r["id"] == i), None)


def pick_product(query, explicit):
    rows = load("product")
    if explicit:
        r = by_id(rows, explicit)
        if not r:
            sys.exit(f"error: producto '{explicit}' no existe (usa: search <texto> -d product)")
        return r, 99.0
    s, r = bm25(rows, DOMAINS["product"][1], query)[0]
    if s < 1.0:
        return by_id(rows, "saas"), 0.0
    return r, s


def pick_style(product, query, explicit, variance):
    rows = load("style")
    if explicit:
        r = by_id(rows, explicit)
        if not r:
            sys.exit(f"error: estilo '{explicit}' no existe")
        return r
    prefs = [p for p in product["styles"].split(";") if p]
    ranked = {r["id"]: s for s, r in bm25(rows, DOMAINS["style"][1], query)}
    best, bscore = None, -1e9
    for r in rows:
        sc = ranked.get(r["id"], 0) * 0.6
        if r["id"] in prefs:
            sc += 6 - prefs.index(r["id"]) * 1.5
        elif ranked.get(r["id"], 0) < 2:
            continue
        if variance:
            sc -= abs(int(r["variance"]) - variance) * 0.6
        if sc > bscore:
            best, bscore = r, sc
    return best or by_id(rows, prefs[0] if prefs else "swiss")


def pick_fonts(product, explicit, query="", style=None):
    rows = load("font")
    if explicit:
        r = by_id(rows, explicit)
        if not r:
            sys.exit(f"error: par tipográfico '{explicit}' no existe")
        return r
    q = f"{query} {style['keywords'] if style else ''}"
    ranked = [(s, r) for s, r in bm25(rows, DOMAINS["font"][1], q) if r["saturated"] != "yes"]
    cands = [fid for fid in product["fonts"].split(";") if fid]
    scored = {r["id"]: s for s, r in ranked}
    if cands and max(scored.get(c, 0) for c in cands) > 2:
        return by_id(rows, max(cands, key=lambda c: scored.get(c, 0)))
    if ranked and ranked[0][0] > 6:  # la consulta pide algo tipográfico concreto
        return ranked[0][1]
    for fid in cands:
        r = by_id(rows, fid)
        if r and r["saturated"] != "yes":
            return r
    return by_id(rows, "geist-pair")


def type_scale(ratio, mode):
    steps = {"xs": -2, "sm": -1, "base": 0, "lg": 1, "xl": 2, "2xl": 3, "3xl": 4, "4xl": 5, "display": 6}
    cap = 48 if mode == "operar" else 96  # display nunca por encima de ~6rem
    out = {}
    for k, e in steps.items():
        if e < 0:  # los pasos pequeños no siguen ratios grandes: piso de legibilidad
            out[k] = 14 if e == -1 else 12
            continue
        out[k] = round(16 * ratio ** e)
    over = out["display"] / cap
    if over > 1:  # comprime los pasos superiores para respetar el tope sin colapsarlos
        for k in ("2xl", "3xl", "4xl", "display"):
            e = steps[k]
            out[k] = round(out["xl"] * (cap / out["xl"]) ** ((e - 2) / 4))
    return out


def google_url(fonts):
    fams = []
    for f in [fonts["heading"], fonts["body"], fonts.get("mono", "")]:
        if f and f not in [x[0] for x in fams]:
            fams.append((f, "wght@400;500;600;700" if f != fonts["heading"] or fonts["heading"] == fonts["body"] else "wght@400;600;700"))
    q = "&".join("family=" + f.replace(" ", "+") + ":" + w for f, w in fams)
    return f"https://fonts.googleapis.com/css2?{q}&display=swap"


def shadows(kind, fg):
    r, g, b = (round(c * 255) for c in hex_to_rgb(fg))
    t = f"{r} {g} {b}"
    if kind == "none":
        return {"sm": "none", "md": "none", "lg": "none"}
    if kind == "border":
        return {"sm": "none", "md": "none", "lg": f"0 12px 32px -12px rgb({t} / 0.18)"}
    if kind == "hard":
        return {"sm": f"2px 2px 0 rgb({t})", "md": f"4px 4px 0 rgb({t})", "lg": f"6px 6px 0 rgb({t})"}
    if kind == "neumorph":
        return {"sm": "4px 4px 8px rgb(0 0 0 / .08), -4px -4px 8px rgb(255 255 255 / .7)",
                "md": "8px 8px 16px rgb(0 0 0 / .08), -8px -8px 16px rgb(255 255 255 / .7)",
                "lg": "12px 12px 24px rgb(0 0 0 / .1), -12px -12px 24px rgb(255 255 255 / .7)"}
    return {"sm": f"0 1px 2px rgb({t} / 0.06), 0 1px 1px rgb({t} / 0.04)",
            "md": f"0 2px 4px rgb({t} / 0.05), 0 6px 16px -4px rgb({t} / 0.10)",
            "lg": f"0 4px 8px rgb({t} / 0.04), 0 18px 40px -12px rgb({t} / 0.18)"}


def motion_spec(n):
    t = tier(n)
    rows = load("motion")
    essentials = [by_id(rows, i) for i in ("press", "hover-color", "state-change")]
    extra = [r for r in rows if r["tier"] == t and r["id"] not in ("press", "hover-color", "state-change")][:4]
    dur = {"sutil": (120, 180, 240), "estándar": (150, 240, 400), "complejo": (160, 300, 700)}[t]
    return t, dur, [r for r in essentials + extra if r]


def generate(args):
    q = args.query
    product, pscore = pick_product(q, args.product)
    style = pick_style(product, q, args.style, args.variance)
    fonts = pick_fonts(product, args.fonts, q, style)
    mode_ui = product["mode"]
    seeds = (product["primary"], product["accent"], product["bg"], product["fg"])
    seed_dark = lum(product["bg"]) < 0.18
    want = args.mode
    if want == "auto":
        qt = set(tokens(q))
        dark_hint = seed_dark or style["mode"] == "oscuro"
        want = "dark" if (qt & {"oscuro", "noche", "nocturno", "oled"} or (dark_hint and not qt & {"claro", "light"})) else "light"
    base = build_palette(*seeds)
    if seed_dark:
        dark, light = base, light_from_dark(base)
    else:
        light, dark = base, dark_from_light(base)
    ratio = MODE_RATIO.get(mode_ui, 1.25)
    if args.variance:
        ratio = round(ratio + (args.variance - 5) * 0.015, 3)
    scale = type_scale(ratio, mode_ui)
    dn = args.density or 5
    dens = "aireado" if dn <= 3 else ("denso" if dn >= 8 else "estándar")
    space = DENSITY[dens]
    radius = RADIUS.get(style["id"], 8)
    shadow_kind = SHADOW.get(style["id"], "soft")
    mot_n = args.motion or (3 if mode_ui in ("operar", "leer") else 5)
    mtier, dur, recipes = motion_spec(mot_n)
    landing = None
    if mode_ui in ("persuadir", "vivir") and product["landing"]:
        landing = by_id(load("landing"), product["landing"].split(";")[0])
    name = args.project or product["product"]
    return {
        "name": name, "query": q, "product": product, "match_score": round(pscore, 2), "style": style,
        "fonts": fonts, "mode_ui": mode_ui, "theme_default": want, "light": light, "dark": dark,
        "ratio": ratio, "scale": scale, "density": dens, "space": space, "radius": radius,
        "shadow_kind": shadow_kind, "shadows_light": shadows(shadow_kind, light["foreground"]),
        "shadows_dark": shadows("border" if shadow_kind == "soft" else shadow_kind, "#000000"),
        "motion": {"tier": mtier, "durations": dur, "recipes": recipes, "dial": mot_n},
        "landing": landing, "dials": {"variance": args.variance, "motion": args.motion, "density": args.density},
    }


# ---------------------------------------------------------------- salidas
def md_design(ds):
    p, s, f = ds["product"], ds["style"], ds["fonts"]
    L, D = ds["light"], ds["dark"]
    lines = [
        f"# DESIGN.md — {ds['name']}",
        "",
        "> Memoria de diseño generada por Aurix. Es un punto de partida: el brief y la marca del usuario mandan.",
        f"> Generado: {dt.date.today().isoformat()} · consulta: \"{ds['query']}\"",
        "",
        "## Producto",
        *(["> ⚠ Sin coincidencia en el catálogo: se usó una base genérica. Repite con `--product <id>` (ver `search -d product`) o decide tú la dirección.", ""] if ds["match_score"] == 0 else []),
        f"- **Tipo detectado:** {p['product']} (`{p['id']}`, coincidencia {ds['match_score']})",
        f"- **Modo dominante:** {ds['mode_ui'].capitalize()}",
        f"- **Claves del sujeto:** {p['considerations']}",
        "",
        "## Dirección",
        f"- **Estilo base:** {s['name']} (`{s['id']}`) — {s['keywords']}",
        f"- **Cómo se ve:** {s['css']}",
        f"- **Efectos permitidos:** {s['effects']}",
        f"- **Estrategia de color:** {p['strategy']}",
        f"- **Tema por defecto:** {'oscuro' if ds['theme_default'] == 'dark' else 'claro'} (ambos generados)",
        "- **El gesto:** _decídelo en la Fase 2 a partir del mundo del sujeto_",
        f"- **Anti-referencias:** {p['avoid']}; {s['risks']}",
    ]
    if any(ds["dials"].values()):
        d = ds["dials"]
        lines.append(f"- **Diales:** variación {d['variance'] or '-'} · movimiento {d['motion'] or '-'} · densidad {d['density'] or '-'}")
    lines += ["", "## Color", "| Rol | Claro | Oscuro | Contraste (claro / oscuro) |", "|---|---|---|---|"]
    pairs = {"foreground": "background", "muted-foreground": "background", "primary-text": "background",
             "on-primary": "primary", "on-accent": "accent", "border-strong": "background", "ring": "background",
             "success": "background", "warning": "background", "danger": "background", "info": "background"}
    for k in L:
        c = ""
        if k in pairs:
            c = f"{contrast(L[k], L[pairs[k]]):.2f}:1 / {contrast(D[k], D[pairs[k]]):.2f}:1 sobre {pairs[k]}"
        lines.append(f"| `{k}` | {L[k]} | {D[k]} | {c} |")
    sc = ds["scale"]
    lines += [
        "", "## Tipografía",
        f"- **Display / titulares:** {f['heading']}",
        f"- **Texto:** {f['body']}",
    ]
    if f.get("mono"):
        lines.append(f"- **Datos / código:** {f['mono']}")
    lines += [
        f"- **Carácter:** {f['mood']} — ideal para {f['best_for']}",
        f"- **Escala:** ratio {ds['ratio']} → " + " · ".join(f"{k} {v}px" for k, v in sc.items()),
        "- **Interlineado:** cuerpo 1.6 (serif 1.65) · titulares 1.1 · medida 60–72ch",
        f"- **Carga:** {google_url(f)}",
        "",
        "## Espacio, forma y profundidad",
        f"- **Densidad:** {ds['density']} → escala " + " / ".join(str(x) for x in ds["space"]) + " px",
        f"- **Radio base:** {ds['radius']}px (pequeño {max(0, ds['radius'] // 2)}px · grande {ds['radius'] * 2 if ds['radius'] else 0}px)",
        f"- **Profundidad:** {ds['shadow_kind']} — sm `{ds['shadows_light']['sm']}` · md `{ds['shadows_light']['md']}`",
        "",
        "## Movimiento",
        f"- **Nivel:** {ds['motion']['tier']} (dial {ds['motion']['dial']})",
        f"- **Duraciones:** micro {ds['motion']['durations'][0]}ms · componente {ds['motion']['durations'][1]}ms · coreografía {ds['motion']['durations'][2]}ms",
        "- **Curvas:** entrada `cubic-bezier(.16,1,.3,1)` · salida `cubic-bezier(.4,0,1,1)` (≈65% de la entrada)",
        "- **Reduced motion:** sustituir desplazamientos por fundidos o nada",
        "- **Recetas:**",
    ]
    for r in ds["motion"]["recipes"]:
        lines.append(f"  - {r['category']} ({r['duration']}): `{r['css']}` — {r['notes']}")
    if ds["landing"]:
        lg = ds["landing"]
        lines += ["", "## Estructura de página sugerida",
                  f"- **Patrón:** {lg['name']} (`{lg['id']}`)",
                  f"- **Secciones:** {lg['sections']}",
                  f"- **CTA:** {lg['cta']}",
                  f"- **Nota:** {lg['notes']}"]
    lines += ["", "## Checklist de entrega"] + [f"- [ ] {c}" for c in CHECKLIST]
    lines += ["", "## Excepciones por página", "_(añade `### Página: <nombre>` con solo lo que difiere)_",
              "", "## Decisiones (registro)", f"- {dt.date.today().isoformat()} — sistema base generado con Aurix — punto de partida — revisar en la Pasada 2"]
    return "\n".join(lines) + "\n"


def css_tokens(ds):
    f, sc = ds["fonts"], ds["scale"]

    def block(pal, sh):
        out = [f"  --color-{k}: {v};" for k, v in pal.items()]
        out += [f"  --shadow-{k}: {v};" for k, v in sh.items()]
        return "\n".join(out)

    fam = lambda n, fb: f"'{n}', {fb}"
    serif = any(w in f["heading"].lower() for w in ("serif", "caslon", "garamond", "bodoni", "gloock", "literata", "spectral", "petrona", "brygada", "alegreya", "vollkorn", "zilla", "bitter", "cinzel", "italiana", "young", "frank", "gelasio", "besley", "mincho", "myeongjo", "naskh", "fraunces", "playfair", "abril"))
    common = [
        f"  --font-display: {fam(f['heading'], 'Georgia, serif' if serif else 'system-ui, sans-serif')};",
        f"  --font-body: {fam(f['body'], 'system-ui, sans-serif')};",
    ]
    if f.get("mono"):
        common.append(f"  --font-mono: {fam(f['mono'], 'ui-monospace, monospace')};")
    common += [f"  --text-{k}: {v / 16:.4g}rem;" for k, v in sc.items()]
    common += [f"  --space-{i + 1}: {v / 16:.4g}rem;" for i, v in enumerate(ds["space"])]
    r = ds["radius"]
    common += [f"  --radius-sm: {r // 2}px;", f"  --radius: {r}px;", f"  --radius-lg: {r * 2}px;", "  --radius-pill: 999px;"]
    d = ds["motion"]["durations"]
    common += [f"  --dur-micro: {d[0]}ms;", f"  --dur: {d[1]}ms;", f"  --dur-slow: {d[2]}ms;",
               "  --ease-out: cubic-bezier(.16, 1, .3, 1);", "  --ease-in: cubic-bezier(.4, 0, 1, 1);",
               "  --measure: 68ch;", "  --leading-body: 1.6;", "  --leading-tight: 1.1;"]
    first, second = ("light", "dark") if ds["theme_default"] == "light" else ("dark", "light")
    sh = {"light": ds["shadows_light"], "dark": ds["shadows_dark"]}
    return (f"/* Aurix · tokens para {ds['name']} · generado {dt.date.today().isoformat()} */\n"
            f":root {{\n  color-scheme: {first} {second};\n" + "\n".join(common) + "\n" + block(ds[first], sh[first]) + "\n}\n"
            f"[data-theme=\"{second}\"] {{\n  color-scheme: {second};\n" + block(ds[second], sh[second]) + "\n}\n"
            f"@media (prefers-color-scheme: {second}) {{\n  :root:not([data-theme]) {{\n" + block(ds[second], sh[second]).replace("\n", "\n  ") + "\n  }\n}\n"
            "::selection { background: var(--color-selection); }\n"
            "@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; } }\n")


def dtcg_tokens(ds):
    col = lambda pal: {k: {"$type": "color", "$value": v} for k, v in pal.items()}
    f = ds["fonts"]
    return {
        "$description": f"Aurix · {ds['name']}",
        "color": {"light": col(ds["light"]), "dark": col(ds["dark"])},
        "font": {"display": {"$type": "fontFamily", "$value": [f["heading"], "sans-serif"]},
                 "body": {"$type": "fontFamily", "$value": [f["body"], "sans-serif"]},
                 **({"mono": {"$type": "fontFamily", "$value": [f["mono"], "monospace"]}} if f.get("mono") else {})},
        "fontSize": {k: {"$type": "dimension", "$value": f"{v / 16:.4g}rem"} for k, v in ds["scale"].items()},
        "space": {str(i + 1): {"$type": "dimension", "$value": f"{v}px"} for i, v in enumerate(ds["space"])},
        "radius": {"sm": {"$type": "dimension", "$value": f"{ds['radius'] // 2}px"},
                   "md": {"$type": "dimension", "$value": f"{ds['radius']}px"},
                   "lg": {"$type": "dimension", "$value": f"{ds['radius'] * 2}px"}},
        "duration": {n: {"$type": "duration", "$value": f"{v}ms"} for n, v in zip(("micro", "base", "slow"), ds["motion"]["durations"])},
        "easing": {"out": {"$type": "cubicBezier", "$value": [0.16, 1, 0.3, 1]}, "in": {"$type": "cubicBezier", "$value": [0.4, 0, 1, 1]}},
    }


def preview_html(ds, css):
    f, L = ds["fonts"], ds["light"]
    pairs = [("foreground", "background"), ("muted-foreground", "background"), ("primary-text", "background"),
             ("on-primary", "primary"), ("on-accent", "accent"), ("danger", "background"), ("success", "background")]
    sw = "".join(
        f'<figure class="sw"><div style="background:var(--color-{k})"></div><figcaption><b>{k}</b><code>var(--color-{k})</code></figcaption></figure>'
        for k in ds["light"])
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{contrast(ds['light'][a], ds['light'][b]):.2f}:1</td><td>{contrast(ds['dark'][a], ds['dark'][b]):.2f}:1</td></tr>" for a, b in pairs)
    spec = "".join(f'<p style="font-size:var(--text-{k});font-family:var(--font-{"display" if k in ("2xl", "3xl", "4xl", "display") else "body"});line-height:1.15;margin:.2em 0">{k} · {v}px — {ds["product"]["product"]}</p>' for k, v in reversed(list(ds["scale"].items())))
    return f"""<!doctype html>
<html lang="es" data-theme="{ds['theme_default']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aurix · {ds['name']}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{google_url(f)}" rel="stylesheet">
<style>
{css}
body{{margin:0;background:var(--color-background);color:var(--color-foreground);font-family:var(--font-body);font-size:var(--text-base);line-height:var(--leading-body)}}
main{{max-width:1080px;margin:0 auto;padding:var(--space-6) var(--space-4)}}
h1,h2{{font-family:var(--font-display);line-height:var(--leading-tight);text-wrap:balance}}
h1{{font-size:var(--text-3xl);margin:0 0 var(--space-2)}} h2{{font-size:var(--text-xl);margin:var(--space-7) 0 var(--space-3)}}
.lead{{color:var(--color-muted-foreground);max-width:var(--measure)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:var(--space-3)}}
.sw{{margin:0;border:1px solid var(--color-border);border-radius:var(--radius);overflow:hidden;background:var(--color-surface)}}
.sw div{{height:56px}} .sw figcaption{{padding:var(--space-2);font-size:var(--text-sm)}} .sw code{{display:block;color:var(--color-muted-foreground);font-size:var(--text-xs)}}
table{{border-collapse:collapse;font-variant-numeric:tabular-nums}} td,th{{border-bottom:1px solid var(--color-border);padding:var(--space-2) var(--space-3);text-align:left}}
.row{{display:flex;flex-wrap:wrap;gap:var(--space-3);align-items:center}}
.btn{{font:inherit;font-weight:600;min-height:44px;padding:0 var(--space-4);border-radius:var(--radius);border:1px solid transparent;cursor:pointer;transition:background-color var(--dur-micro) var(--ease-out),transform var(--dur-micro) var(--ease-out)}}
.btn:active{{transform:scale(.97)}} .btn:focus-visible,input:focus-visible{{outline:2px solid var(--color-ring);outline-offset:2px}}
.primary{{background:var(--color-primary);color:var(--color-on-primary)}} .primary:hover{{background:var(--color-primary-hover)}}
.secondary{{background:var(--color-surface-2);color:var(--color-foreground);border-color:var(--color-border)}}
.accent{{background:var(--color-accent);color:var(--color-on-accent)}}
.btn:disabled{{opacity:.45;cursor:not-allowed}}
.card{{background:var(--color-surface);border:1px solid var(--color-border);border-radius:var(--radius-lg);padding:var(--space-5);box-shadow:var(--shadow-md);max-width:420px}}
label{{display:block;font-weight:600;margin-bottom:var(--space-1)}}
input{{font:inherit;width:100%;box-sizing:border-box;min-height:44px;padding:0 var(--space-3);border-radius:var(--radius);border:1px solid var(--color-border-strong);background:var(--color-background);color:var(--color-foreground)}}
.help{{color:var(--color-muted-foreground);font-size:var(--text-sm);margin:var(--space-1) 0 var(--space-4)}}
.err input{{border-color:var(--color-danger)}} .err .help{{color:var(--color-danger)}}
.toggle{{position:fixed;top:var(--space-3);right:var(--space-3)}}
</style></head>
<body><main>
<button class="btn secondary toggle" type="button" onclick="var r=document.documentElement;r.dataset.theme=r.dataset.theme==='dark'?'light':'dark'">Cambiar tema</button>
<h1>{ds['name']}</h1>
<p class="lead">{ds['style']['name']} · {f['heading']} + {f['body']} · modo {ds['mode_ui']} · ratio {ds['ratio']}. Vista previa del sistema base: decide el gesto y ajusta en la Pasada 2.</p>
<h2>Paleta</h2><div class="grid">{sw}</div>
<h2>Contraste verificado</h2><table><thead><tr><th>Texto</th><th>Fondo</th><th>Claro</th><th>Oscuro</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Tipografía</h2>{spec}
<p style="max-width:var(--measure)">El texto corrido se mantiene entre 60 y 72 caracteres por línea, con un interlineado de 1.6 para que la lectura sea cómoda en cualquier pantalla y la jerarquía se construya con tamaño, peso y espacio.</p>
<h2>Botones</h2><div class="row"><button class="btn primary" type="button">Crear proyecto</button><button class="btn secondary" type="button">Cancelar</button><button class="btn accent" type="button">Destacar</button><button class="btn primary" type="button" disabled>Deshabilitado</button></div>
<h2>Tarjeta y formulario</h2>
<div class="card"><form onsubmit="return false">
<label for="em">Correo</label><input id="em" type="email" autocomplete="email" value="ana@ejemplo.com"><p class="help">Te enviaremos la confirmación aquí.</p>
<div class="err"><label for="nm">Nombre</label><input id="nm" aria-invalid="true" aria-describedby="nm-e"><p class="help" id="nm-e">Escribe tu nombre para continuar.</p></div>
<button class="btn primary" type="submit">Guardar cambios</button></form></div>
</main></body></html>
"""


def cmd_system(args):
    ds = generate(args)
    css = css_tokens(ds)
    if args.json:
        out = {k: v for k, v in ds.items() if k not in ("product", "style", "fonts", "landing")}
        out.update(product=ds["product"]["id"], style=ds["style"]["id"], fonts=ds["fonts"]["id"],
                   landing=ds["landing"]["id"] if ds["landing"] else None)
        out["motion"] = {**ds["motion"], "recipes": [r["id"] for r in ds["motion"]["recipes"]]}
        print(json.dumps(out, ensure_ascii=False, indent=2))
    md = md_design(ds)
    if not args.out:
        if not args.json:
            print(md)
            if args.tokens in ("css", "both"):
                print("```css\n" + css + "```")
            if args.tokens in ("dtcg", "both"):
                print("```json\n" + json.dumps(dtcg_tokens(ds), ensure_ascii=False, indent=2) + "\n```")
        return 0
    os.makedirs(args.out, exist_ok=True)
    written = []

    def write(path, text):
        if os.path.exists(path) and not args.force:
            print(f"omitido (ya existe, usa --force solo con permiso del usuario): {path}", file=sys.stderr)
            return
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        written.append(path)

    if args.page:
        pdir = os.path.join(args.out, "design", "pages")
        os.makedirs(pdir, exist_ok=True)
        slug = re.sub(r"[^a-z0-9]+", "-", norm(args.page)).strip("-")
        write(os.path.join(pdir, f"{slug}.md"),
              f"# Página: {args.page}\n\n> Hereda de DESIGN.md. Escribe solo lo que difiere.\n\n"
              f"## Propósito de la página\n- \n\n## Diferencias de layout\n- \n\n## Diferencias de color / tipografía\n- \n\n"
              f"## Componentes específicos\n- \n\n## Estados especiales\n- \n")
    else:
        write(os.path.join(args.out, "DESIGN.md"), md)
    if args.tokens in ("css", "both"):
        write(os.path.join(args.out, "tokens.css"), css)
    if args.tokens in ("dtcg", "both"):
        write(os.path.join(args.out, "tokens.json"), json.dumps(dtcg_tokens(ds), ensure_ascii=False, indent=2) + "\n")
    if args.preview:
        write(os.path.join(args.out, "aurix-preview.html"), preview_html(ds, css))
    for w in written:
        print(f"escrito: {w}")
    return 0


def cmd_search(args):
    dom = args.domain or detect_domain(args.query)
    rows = load(dom)
    res = [(s, r) for s, r in bm25(rows, DOMAINS[dom][1], args.query) if s > 0.3][: args.n]
    if args.json:
        print(json.dumps({"domain": dom, "results": [{"score": round(s, 2), **r} for s, r in res]}, ensure_ascii=False, indent=2))
        return 0
    print(f"dominio: {dom}")
    if not res:
        print("sin resultados — usa tu criterio y dilo en la entrega")
        return 0
    for s, r in res:
        print(f"\n[{r['id']}] ({s:.1f})")
        for k, v in r.items():
            if k != "id" and v:
                print(f"  {k}: {v}")
    return 0


# ---------------------------------------------------------------- stress (datos del peor caso)
LONG = "Supercalifragilisticoespialidoso" * 3
STRESS = {
    "name": ["María de los Ángeles Fernández-Villaseñor de la Concepción", "O'Brien-Núñez", "Li", "X", "",
             "   ", "José 🌵 Pérez", "山田 太郎", "محمد عبد الله", "Ŝtefan Ægirsson-Þórsdóttir", LONG],
    "email": ["a@b.co", "nombre.apellido.segundo.apellido+etiqueta.larga@subdominio.organizacion-ejemplo.example",
              "usuario@xn--espaol-zwa.example", "", "sin-arroba.example"],
    "title": ["Ok", "", "Informe trimestral consolidado de indicadores de desempeño regional y comparativo interanual 2019–2026",
              LONG, "ⓘ ¿Título con símbolos «raros» — y comillas “tipográficas”?", "مرحبا بالعالم"],
    "text": ["", ".", "Una línea.", ("Párrafo largo de prueba con palabras normales que se repite. " * 12).strip(),
             "https://ejemplo.example/una/ruta/muy/larga/sin/espacios/que/no/se/puede/cortar?param=" + "x" * 60,
             "Línea 1\nLínea 2\n\n\nLínea 5 tras varios saltos", "😀" * 30],
    "number": [0, -1, 1, 7, 0.1 + 0.2, 1234.56789, 999999, 1000000, 1234567890, -98765.4321],
    "price": [0, 0.01, 9.99, 1000, 99999.99, 1234567.89, 1250000000, -50],
    "date": ["hoy", "hace 1 minuto", "1970-01-01", "1999-12-31T23:59:59Z", "2099-12-31", "2026-02-29 (inválida)",
             "2026-03-08T02:30 (cambio de horario)", ""],
    "url": ["https://a.co", "https://subdominio.muy.largo.ejemplo.example/" + "segmento/" * 10, "", "no-es-una-url"],
    "tags": [[], ["uno"], ["etiqueta-corta", "otra"], ["etiqueta"] * 25, [LONG]],
    "avatar": [None, "https://ejemplo.invalid/404.png", "imagen-muy-ancha-4000x200.png", "imagen-transparente.png"],
    "count": [0, 1, 2, 5, 11, 21, 101, 1000, 1000000],
    "list": ["0 elementos", "1 elemento", "2 elementos", "1000 elementos"],
}


def cmd_stress(args):
    keys = [k.strip() for k in args.fields.split(",")] if args.fields else list(STRESS)
    bad = [k for k in keys if k not in STRESS]
    if bad:
        print(f"campos desconocidos: {', '.join(bad)} · disponibles: {', '.join(STRESS)}", file=sys.stderr)
        return 1
    data = {k: STRESS[k] for k in keys}
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0
    for k, vals in data.items():
        print(f"\n{k}:")
        for v in vals:
            print(f"  - {v!r}")
    print("\nPrueba también: traducción +40 % de longitud, RTL (dir=rtl), zoom 200 %, sin red e imágenes rotas.")
    return 0


# ---------------------------------------------------------------- context y trend
UI_EXT = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
SKIP = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".svelte-kit", "out", "coverage", "vendor", ".venv", "venv"}


def cmd_context(args):
    root = os.path.abspath(args.path)
    sig = {"root": root, "stack": [], "styling": [], "components": [], "motion_libs": [], "platform": "web",
           "files": {}, "ui_files": 0, "ui_targets": [], "critique_latest": None}
    pj = os.path.join(root, "package.json")
    if os.path.exists(pj):
        try:
            with open(pj, encoding="utf-8") as fh:
                pkg = json.load(fh)
            deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
            for k, label, bucket in [
                ("next", "Next.js", "stack"), ("nuxt", "Nuxt", "stack"), ("@sveltejs/kit", "SvelteKit", "stack"),
                ("astro", "Astro", "stack"), ("@angular/core", "Angular", "stack"), ("vue", "Vue", "stack"),
                ("react", "React", "stack"), ("svelte", "Svelte", "stack"), ("solid-js", "Solid", "stack"),
                ("expo", "Expo / React Native", "stack"), ("react-native", "React Native", "stack"),
                ("electron", "Electron", "stack"), ("@tauri-apps/api", "Tauri", "stack"),
                ("tailwindcss", "Tailwind", "styling"), ("styled-components", "styled-components", "styling"),
                ("@emotion/react", "Emotion", "styling"), ("sass", "Sass", "styling"),
                ("@mui/material", "MUI", "components"), ("@chakra-ui/react", "Chakra", "components"),
                ("@radix-ui/react-slot", "Radix/shadcn", "components"), ("@nuxt/ui", "Nuxt UI", "components"),
                ("@mantine/core", "Mantine", "components"), ("antd", "Ant Design", "components"),
                ("framer-motion", "Framer Motion", "motion_libs"), ("motion", "Motion", "motion_libs"),
                ("gsap", "GSAP", "motion_libs"), ("lucide-react", "Lucide", "components"),
                ("@phosphor-icons/react", "Phosphor", "components")]:
                if k in deps:
                    sig[bucket].append(f"{label} {deps[k]}".strip())
            if "tailwindcss" in deps:
                sig["tailwind_major"] = re.sub(r"[^\d.]", "", deps["tailwindcss"]).split(".")[0] or None
        except (OSError, ValueError):
            sig["stack"].append("package.json ilegible")
    for fn, label, plat in [("pubspec.yaml", "Flutter", "adaptive"), ("Package.swift", "Swift", "ios"),
                            ("build.gradle.kts", "Android/Gradle", "android"), ("build.gradle", "Android/Gradle", "android"),
                            ("composer.json", "PHP/Laravel", "web"), ("Gemfile", "Ruby", "web"), ("app.json", "Expo app.json", "adaptive")]:
        if os.path.exists(os.path.join(root, fn)):
            sig["stack"].append(label)
            if plat != "web":
                sig["platform"] = plat
    for fn in ("DESIGN.md", "PRODUCT.md", "design-system/MASTER.md", "components.json", "tailwind.config.js",
               "tailwind.config.ts", "tailwind.config.mjs", ".aurix/config.json"):
        sig["files"][fn] = os.path.exists(os.path.join(root, fn))
    count = 0
    for dp, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith(".")]
        for n in names:
            if os.path.splitext(n)[1].lower() in UI_EXT:
                count += 1
                if len(sig["ui_targets"]) < 12:
                    sig["ui_targets"].append(os.path.relpath(os.path.join(dp, n), root))
        if count > 5000:
            break
    sig["ui_files"] = count
    cdir = os.path.join(root, ".aurix", "critique")
    if os.path.isdir(cdir):
        snaps = sorted(f for f in os.listdir(cdir) if f.endswith(".md"))
        if snaps:
            sig["critique_latest"] = parse_snapshot(os.path.join(cdir, snaps[-1]))
    sug = []
    if not sig["files"]["PRODUCT.md"]:
        sug.append(("contexto", "no hay PRODUCT.md: fija sujeto, audiencia y principios antes de diseñar"))
    if count == 0:
        sug.append(("crear", "no hay archivos de UI: empezar una superficie nueva"))
    else:
        if not sig["files"]["DESIGN.md"] and not sig["files"]["design-system/MASTER.md"]:
            sug.append(("documentar", "hay UI pero no memoria de diseño: extraer DESIGN.md del código"))
        cl = sig["critique_latest"]
        if not cl:
            sug.append(("criticar", "no hay críticas guardadas: medir el estado actual"))
        elif int(cl.get("p0", 0) or 0) + int(cl.get("p1", 0) or 0) > 0:
            sug.append(("pulir", f"la última crítica dejó P0/P1 pendientes ({cl.get('target', '')})"))
        sug.append(("auditar", "revisión técnica de accesibilidad, rendimiento y responsive"))
    sig["suggestions"] = [{"command": c, "why": w} for c, w in sug[:3]]
    if args.json:
        print(json.dumps(sig, ensure_ascii=False, indent=2))
    else:
        print(f"raíz: {root}\nplataforma: {sig['platform']}\nstack: {', '.join(sig['stack']) or '(no detectado)'}")
        print(f"estilos: {', '.join(sig['styling']) or '-'} · componentes: {', '.join(sig['components']) or '-'} · movimiento: {', '.join(sig['motion_libs']) or '-'}")
        print("memoria: " + ", ".join(f"{k} {'✓' if v else '✗'}" for k, v in sig["files"].items()))
        print(f"archivos de UI: {count}")
        print("sugerencias:")
        for s in sig["suggestions"]:
            print(f"  /aurix {s['command']} — {s['why']}")
    return 0


def parse_snapshot(path):
    meta = {"file": os.path.basename(path)}
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    return meta


def cmd_trend(args):
    cdir = os.path.join(os.path.abspath(args.path), ".aurix", "critique")
    if not os.path.isdir(cdir):
        print("sin críticas guardadas (.aurix/critique/ no existe)")
        return 0
    snaps = [parse_snapshot(os.path.join(cdir, f)) for f in sorted(os.listdir(cdir)) if f.endswith(".md")]
    by = {}
    for s in snaps:
        by.setdefault(s.get("target", "?"), []).append(s)
    for t, items in by.items():
        print(f"\nTendencia de {t} (últimas {min(len(items), args.n)}):")
        for s in items[-args.n:]:
            print(f"  {s.get('date', '?'):<12} puntaje {s.get('score', '?'):<8} P0 {s.get('p0', 0)} · P1 {s.get('p1', 0)} · P2 {s.get('p2', 0)} · P3 {s.get('p3', 0)}")
    return 0


def main(argv):
    ap = argparse.ArgumentParser(prog="aurix", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("-d", "--domain", choices=list(DOMAINS))
    s.add_argument("-n", type=int, default=3)
    s.add_argument("--json", action="store_true")
    g = sub.add_parser("system")
    g.add_argument("query")
    g.add_argument("-p", "--project")
    g.add_argument("--product")
    g.add_argument("--style")
    g.add_argument("--fonts")
    g.add_argument("--mode", choices=["auto", "light", "dark"], default="auto")
    for d in ("variance", "motion", "density"):
        g.add_argument(f"--{d}", type=int, choices=range(1, 11), metavar="1-10")
    g.add_argument("--out")
    g.add_argument("--page")
    g.add_argument("--tokens", choices=["css", "dtcg", "both"])
    g.add_argument("--preview", action="store_true")
    g.add_argument("--force", action="store_true")
    g.add_argument("--json", action="store_true")
    c = sub.add_parser("context")
    c.add_argument("path", nargs="?", default=".")
    c.add_argument("--json", action="store_true")
    t = sub.add_parser("trend")
    t.add_argument("path", nargs="?", default=".")
    t.add_argument("-n", type=int, default=5)
    x = sub.add_parser("stress")
    x.add_argument("--fields", help="lista separada por comas: " + ",".join(STRESS))
    x.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "system" and a.preview and not a.tokens:
        a.tokens = "css"
    return {"search": cmd_search, "system": cmd_system, "context": cmd_context, "trend": cmd_trend,
            "stress": cmd_stress}[a.cmd](a)


if __name__ == "__main__":
    for st in (sys.stdout, sys.stderr):
        if hasattr(st, "reconfigure"):
            st.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
