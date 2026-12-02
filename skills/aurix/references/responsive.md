# Responsive y adaptación

Comando: `/aurix adaptar` (adapt). Adaptar es repensar la experiencia para un contexto, no escalar píxeles.

## Principios
- Mobile-first con `min-width`. Breakpoints guiados por el contenido; si necesitas referencias: 640 / 768 / 1024 / 1280. Rangos de prueba: móvil 320–767, tablet 768–1023, escritorio 1024+.
- Valores fluidos con `clamp()` (tipografía display, espacios de sección).
- Container queries para componentes que viven en contextos de distinto ancho.
- Reordena por prioridad en móvil (lo más importante primero), no solo apiles.

## Entrada y dispositivo
- `@media (hover: hover) and (pointer: fine)` para hovers; nada importante depende solo de hover.
- `@media (pointer: coarse)` para agrandar objetivos.
- Objetivos ≥ 44×44px, ≥ 8px de separación; zona del pulgar para acciones frecuentes en móvil.
- `touch-action: manipulation` en controles para evitar el retraso de doble toque.

## Pantalla
- Áreas seguras: `viewport-fit=cover` + `env(safe-area-inset-*)`.
- Alturas de viewport: `100dvh` / `min-h-dvh`, no `100vh`.
- Nunca deshabilites el zoom (`maximum-scale=1` / `user-scalable=no`).
- Soporta orientación horizontal en móvil y tablet.
- Cuerpo ≥ 16px en móvil; medida de 35–60 caracteres.

## Patrones
- Navegación: barra inferior o menú compacto en móvil; lateral en ≥ 1024px.
- Tablas: en móvil, tarjetas con `data-label` por celda o scroll horizontal con primera columna fija; nunca texto de 8px.
- Divulgación progresiva con `<details>/<summary>`.
- Formularios de una columna en móvil.
- Imágenes: `srcset` con descriptores `w` + `sizes`; `<picture>` para dirección de arte; `aspect-ratio` para evitar saltos.

## Contextos extra
- **Impresión**: `@media print` — oculta navegación, muestra URLs de enlaces, fondo blanco.
- **Email HTML**: ancho máx. 600px, tablas para layout, estilos en línea, sin hover ni fuentes web garantizadas.
- **Kioscos / TV**: objetivos ≥ 60px, lectura a distancia, navegación por foco/mando.

## Controles personalizados
Para sliders, lienzos o superficies de arrastre: prueba el gesto principal con toque, confirma que el scroll de la página sigue funcionando encima, y declara de dónde viene la evidencia (viewport emulado, toque sintetizado, motor real o dispositivo).

## Nativo
iOS, Android, Flutter y React Native: ver `platforms.md`. Web táctil que debe sentirse app (tap, zoom de inputs, teclado, muesca): `mobile-web.md`. Gestos: `gestures.md`.

## Verificación
Capturas a 375, 768, 1024/1280 y 1440 px, zoom 200 %, horizontal en móvil; sin scroll horizontal accidental; textos largos sin romper.
