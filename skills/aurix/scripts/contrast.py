#!/usr/bin/env python3
"""Calculadora de contraste WCAG 2.x (solo biblioteca estándar).

Uso:
  python contrast.py "#texto" "#fondo" ["#texto2" "#fondo2" ...]   # pares
  python contrast.py --matrix "#a" "#b" "#c" ...                    # todos contra todos
  python contrast.py --json "#111" "#fff"

Umbrales: AA texto normal 4.5, AA texto grande / UI 3.0, AAA normal 7.0, AAA grande 4.5.
Código de salida: 0 si todos los pares pasan AA normal, 2 si alguno falla, 1 si hay error de entrada.
"""
import itertools
import json
import re
import sys

HEX = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")


def parse(h):
    m = HEX.match(h.strip())
    if not m:
        raise ValueError(f"color no válido: {h!r} (usa #rgb o #rrggbb)")
    s = m.group(1)
    if len(s) in (3, 4):
        s = "".join(c * 2 for c in s)
    alpha = len(s) == 8 and s[6:] != "ff"
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)), alpha


def luminance(rgb):
    def ch(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def verdict(r):
    return {
        "aa_normal": r >= 4.5,
        "aa_large_ui": r >= 3.0,
        "aaa_normal": r >= 7.0,
        "aaa_large": r >= 4.5,
    }


def main(argv):
    as_json = "--json" in argv
    matrix = "--matrix" in argv
    colors = [a for a in argv if not a.startswith("--")]
    if not colors or (not matrix and len(colors) % 2):
        print(__doc__)
        return 1
    try:
        parsed = [(c, *parse(c)) for c in colors]
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    pairs = (itertools.combinations(parsed, 2) if matrix
             else zip(parsed[0::2], parsed[1::2]))
    rows, failed = [], False
    for (fa, ra, aa), (fb, rb, ab) in pairs:
        r = ratio(ra, rb)
        v = verdict(r)
        failed |= not v["aa_normal"]
        rows.append({"fg": fa, "bg": fb, "ratio": round(r, 2), **v,
                     "alpha_ignored": aa or ab})

    if as_json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        ok = lambda b: "✓" if b else "✗"
        print(f"{'texto':<11}{'fondo':<11}{'ratio':>7}  AA  AA-grande/UI  AAA")
        for row in rows:
            note = "  (alfa ignorado: mide el color compuesto final)" if row["alpha_ignored"] else ""
            print(f"{row['fg']:<11}{row['bg']:<11}{row['ratio']:>6}:1  {ok(row['aa_normal'])}   "
                  f"{ok(row['aa_large_ui'])}             {ok(row['aaa_normal'])}{note}")
    return 2 if failed else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
