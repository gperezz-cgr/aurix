# Auditoría técnica

Comando: `/aurix auditar` (audit). Mide calidad de implementación con evidencia; no juzga estética (eso es `critique.md`). No edites salvo que lo pidan.

## Cinco dimensiones (0–4 cada una, total /20)
Revisa primero la **integridad de implementación**, porque invalida el resto si falla.

| Dimensión | Qué comprobar |
|---|---|
| Integridad de implementación | El build compila; sin errores de consola; enlaces y acciones funcionan; nada de assets rotos ni contenido de ejemplo |
| Accesibilidad | Semántica, nombres accesibles, teclado y orden de foco, foco visible, contraste medido (4.5 / 3 / 7 AAA), `alt`, `lang`, objetivos ≥ 24px CSS (WCAG 2.5.8; recomendado 44px), reduced-motion, formularios con errores accesibles |
| Rendimiento | LCP < 2.5 s, INP < 200 ms, CLS < 0.1; peso de fuentes e imágenes; JS de terceros; librerías pesadas para efectos simples |
| Theming | Todo valor sale de tokens; claro/oscuro coherentes; sin colores hardcodeados (`slop_scan.py --design DESIGN.md`) |
| Responsive | 375/768/1280/1440, zoom 200 %, sin scroll horizontal, áreas seguras, textos largos |

Bandas: 18–20 excelente · 14–17 bueno · 10–13 aceptable · 6–9 pobre · 0–5 crítico. Hallazgos con P0–P3 (ver `critique.md`).

Revisiones RTL solo si el documento declara `dir="rtl"` o el producto lo necesita.

## Evidencia
- `python scripts/slop_scan.py <src> --json` (todas las reglas).
- `python scripts/contrast.py --matrix <colores del sistema>`.
- Navegador: consola, red (pesos), capturas por ancho; Lighthouse si el entorno lo permite.
- Apps de escritorio con Chromium (Electron): depuración remota en `127.0.0.1` si el usuario lo habilita.

## Informe
```
## Puntuación
| Dimensión | Nota | Evidencia |
Total: NN/20 (banda)

## Hallazgos
### P0
- [archivo:línea] Problema → Corrección
...
## Lo que está bien
## Siguiente paso: /aurix <comando>
```
Guárdalo, si el usuario no se opone, en `.aurix/audit/AAAA-MM-DD-<slug>.md`.

## Fundamentos de producto (opcional, `/aurix fundamentos`)
Ver `foundations.md` para la lista de verificación de lanzamiento (404, iconos, previews sociales, páginas legales, secretos fuera del repo, etc.).
