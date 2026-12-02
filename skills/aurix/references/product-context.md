# Memoria del proyecto: PRODUCT.md, DESIGN.md y configuración

Comandos: `/aurix contexto` (init: escribe PRODUCT.md), `/aurix documentar` (escribe DESIGN.md desde el código), `/aurix extraer` (consolida patrones repetidos en el sistema), `/aurix sistema` (genera un sistema nuevo con `scripts/aurix.py system`).

Regla: lo que vive en estos archivos es ley para todas las sesiones (Ley 1). Nunca los sobrescribas sin preguntar: ofrece **actualizar**, **reemplazar** o **fusionar**.

## PRODUCT.md (qué es, no cómo se ve)
Hasta 3 preguntas por ronda; ninguna estética. Plantilla:
```
# Producto
<!-- aurix:product 1 -->
## Plataforma
web | ios | android | adaptativa
## Stack
<solo si es proyecto nuevo>
## Usuarios
<quién, contexto, nivel de experiencia, necesidades de accesibilidad>
## Propósito
<el trabajo principal que resuelve>
## Posicionamiento
<frente a qué alternativas; qué lo hace distinto>
## Contexto de uso
<dónde, cuándo, con qué dispositivo, con qué prisa>
## Capacidades y restricciones
<técnicas, legales, de contenido>
## Compromisos de marca
<obligatorios: logo, colores, fuentes, tono> (opcional)
## Evidencia disponible
<datos, testimonios, cifras, fotos reales que se pueden usar>
## Principios de producto
<3–5 frases de decisión: "preferimos X aunque cueste Y">
## Accesibilidad e inclusión
<objetivo WCAG, idiomas, RTL> (opcional)
```
Sin recetas visuales aquí: eso va en DESIGN.md.

## DESIGN.md (cómo se ve y se comporta)
Plantilla en `assets/DESIGN.template.md`. Secciones fijas en este orden: Producto · Dirección (incluye el contrato de dirección) · Tokens (color, tipografía, espacio, forma, profundidad, movimiento) · Componentes · Copy · Hacer y no hacer · Excepciones por página · Decisiones.
- En cada sección, 1–3 **reglas con nombre** ("La regla del acento único: el naranja solo marca la acción primaria").
- Los tokens pueden acompañarse de `tokens.css` / `tokens.json` (W3C DTCG) generados por `aurix.py system --tokens both`.
- **Semilla**: si se escribe antes de construir, márcalo con `> SEMILLA: dirección propuesta, aún no construida`. Al construir, quita la marca.

## Documentar (desde código)
Escanea tokens (`tailwind.config`, `@theme`, variables CSS, theme de la librería), las fuentes cargadas, los componentes y sus estados, y escribe DESIGN.md con lo que **existe**, no con lo ideal. Marca incoherencias encontradas en "Decisiones" como pendientes.

## Extraer
Consolida en el sistema los patrones usados 3+ veces con la misma intención. Seis pasos: descubrir → identificar → planificar → extraer y enriquecer (estados, accesibilidad) → migrar los usos → documentar. No crees un design system completo sin preguntar.

## Configuración opcional `.aurix/`
- `.aurix/ignore` — reglas del escáner ignoradas en el proyecto (una por línea; `regla:valor` para un valor concreto, p. ej. `overused-font:inter` si es la fuente de marca). Solo con evidencia; el usuario aprueba ignorar reglas enteras.
- `.aurix/critique/` — instantáneas de crítica (ver `critique.md`); `ignore.md` para hallazgos descartados.
- `.aurix/audit/` — informes de auditoría.
Sugiere al usuario versionar PRODUCT.md, DESIGN.md y `.aurix/ignore`.
