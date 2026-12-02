# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/); versiones con [SemVer](https://semver.org/lang/es/).

## [1.0.0] — 2026-12-02

Primera versión pública.

### Agregado
- Skill `aurix` para Claude Code y Codex: cinco leyes, enrutado de 31 comandos, fases 1–7, modos, intensidad y diales.
- 25 referencias: crear mundos, direcciones, tipografía, color, layout, movimiento (con coreografía, vocabulario y auditorías), gestos, web nativa en móvil, interacción, responsive, textos, crítica, auditoría, variantes con selector de prototipo, datos del peor caso, aprendizaje de gusto, contexto de producto, plataformas, gráficos, reglas UX, fundamentos de lanzamiento, hook.
- Catálogos propios: 118 productos, 44 estilos, 65 pares tipográficos, 26 patrones de landing, 21 gráficos, 16 recetas de movimiento y 38 librerías.
- `aurix.py`: `context`, `search`, `system` (DESIGN.md, tokens CSS/DTCG y vista previa con contraste verificado), `trend` y `stress`.
- `slop_scan.py`: 59 reglas de accesibilidad, slop visual, tipografía, color, layout, movimiento, rendimiento y textos.
- `contrast.py`: contraste WCAG por pares o matriz.
- `hook_scan.py`: hook opcional para Claude Code (Edit/Write) y Codex (apply_patch).
- Subagente `@aurix` para Claude Code, manifiesto de plugin y marketplace.
- Metadatos para Codex (`agents/openai.yaml`).
- Instaladores `install.ps1` e `install.sh`.
