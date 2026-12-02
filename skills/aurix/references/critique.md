# Crítica

Comando: `/aurix criticar` (critique). Un juicio de diseño accionable, no una lista de gustos. Para la revisión técnica usa `audit.md`.

## Invariantes
- **Dos evaluaciones aisladas.** Si puedes lanzar subagentes, lanza dos en paralelo:
  - **A — juicio de diseño**: recibe la interfaz (capturas/código) y esta rúbrica, **sin** salida del escáner.
  - **B — evidencia**: ejecuta `slop_scan.py` (y `contrast.py`, capturas a 375/768/1280/1440 si hay navegador) y devuelve hallazgos.
  Luego sintetiza tú. Si no puedes usar subagentes, haz A completo antes de mirar B y abre el informe con `⚠ DEGRADADO: evaluación en un solo contexto (<motivo>)`.
- Sin render: añade `⚠ Evaluación sin render: basada solo en código.`
- Lee `.aurix/critique/ignore.md` si existe y omite en silencio lo que coincida.

## Evaluación A
1. **Especificidad**: ¿podría un producto no relacionado usar esta interfaz sin cambios? Si sí, es genérica — dilo primero.
2. Impresión global y jornada emocional (regla pico-final: el momento más intenso y el final pesan más).
3. **Heurísticas de usabilidad**, 0–4 cada una (0 roto · 1 pobre · 2 aceptable · 3 bueno · 4 excelente):
   1. Visibilidad del estado del sistema
   2. Coincidencia con el mundo real (lenguaje del usuario)
   3. Control y libertad (deshacer, salir)
   4. Consistencia y estándares
   5. Prevención de errores
   6. Reconocer antes que recordar
   7. Flexibilidad y eficiencia (atajos para expertos)
   8. Diseño estético y minimalista
   9. Ayuda para reconocer, diagnosticar y recuperarse de errores
   10. Ayuda y documentación
   Total sobre 40. La 7 y la 10 pueden ser n/a en Persuadir y Vivir; renormaliza (p. ej. 26/32).
   Bandas: 36–40 excelente · 28–35 bueno · 20–27 aceptable · 12–19 pobre · 0–11 crítico (con renormalización: 90/70/50/30 %).
4. **Carga cognitiva** — 8 comprobaciones; cuenta las que fallan (0–1 baja · 2–3 moderada · 4+ alta):
   foco único · bloques de ≤ 4 · agrupación visible · jerarquía clara · una decisión a la vez · ≤ 4 opciones por decisión · nada que recordar entre pantallas · divulgación progresiva.
   Memoria de trabajo: ≤ 4 elementos bien, 5–7 límite, 8+ sobrecarga; navegación principal ≤ 5–7 ítems.
   Patrones de violación a nombrar: muro de opciones, puente de memoria, navegación escondida, barrera de jerga, ruido visual de fondo, patrón inconsistente, tarea múltiple simultánea, cambio de contexto.
5. **Personas** (elige según la superficie):
   - **Ágata, experta impaciente**: tarea principal en < 60 s, atajos, onboarding saltable.
   - **Bruno, primera vez**: primera acción clara en < 5 s, iconos con etiqueta.
   - **Celia, depende de accesibilidad**: teclado, foco, 4.5:1, lector de pantalla, zoom 200 %.
   - **Darío, probador de estrés**: bordes, refrescar a mitad de flujo, fallos silenciosos.
   - **Elena, móvil y distraída**: una mano, zona del pulgar, 44×44px, 3G, estado que persiste.
   | Superficie | Personas |
   |---|---|
   | Landing | Bruno, Darío, Elena |
   | Dashboard / analítica | Ágata, Celia |
   | Checkout | Elena, Darío, Bruno |
   | Onboarding | Bruno, Elena |
   | Formularios | Bruno, Celia, Elena |
   Añade 1–2 personas del proyecto si `PRODUCT.md` describe usuarios.
6. Devuelve: 2–3 fortalezas, 3–5 problemas prioritarios, notas menores.

## Prioridades
- **P0 bloqueante** — impide la tarea o excluye usuarios.
- **P1 grave** — corregir antes de publicar.
- **P2 menor** — pulido visible.
- **P3 detalle**.
Desempate: ¿haría esto que alguien escriba a soporte? Entonces sube un nivel.

## Informe
```
<banner degradado / sin render si aplica>
Método: <cómo se evaluó>

## Heurísticas
| # | Heurística | Nota | Comentario |
Total: NN/40 (banda)

## ¿Es específica?
<veredicto>

## Impresión general
## Lo que funciona (2–3)
## Problemas prioritarios (3–5)
### [P1] <título>
- Qué: …  · Por qué: …  · Corrección: …  · Comando sugerido: /aurix <comando>
## Alertas por persona
## Observaciones menores
## Preguntas
```
Termina con 2–4 preguntas de 2–3 opciones concretas cuando haya 3+ problemas prioritarios en una sesión interactiva; si no las haces, escribe `Preguntas omitidas: <motivo>`. Cierra con un resumen de acciones que use solo comandos de Aurix y termine en `/aurix pulir`.

## Guardar el resultado (instantánea)
Guarda la crítica en `.aurix/critique/AAAA-MM-DD-<slug>.md` con este encabezado (lo leen `aurix.py trend` y `aurix.py context`):
```
---
target: <ruta o URL>
date: AAAA-MM-DD
score: 26/40
p0: 0
p1: 2
p2: 3
p3: 1
---
```
Después muestra la tendencia: `python scripts/aurix.py trend`. Si el usuario dice que no guarde informes, no lo hagas. `/aurix pulir` lee la última instantánea como lista de pendientes y la da por cerrada cuando P0/P1 quedan en cero.
