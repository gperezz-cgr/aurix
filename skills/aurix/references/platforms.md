# Notas por plataforma y stack

Regla general: sigue las convenciones del repo antes que estas notas. Esto cubre lo que conviene saber cuando el repo no lo decide.

## Web
**Tailwind**: define tokens en el tema (`@theme` en v4, `theme.extend` en v3) — colores, fuentes, radios, sombras — y usa solo esas clases. Evita valores arbitrarios (`text-[#123456]`) salvo excepciones justificadas. Extrae componentes cuando una combinación de clases se repite 3+ veces. Usa `focus-visible:` y `motion-safe:`/`motion-reduce:`.

**shadcn/ui**: personaliza vía variables CSS del tema, no editando cada componente; respeta la composición (Radix) para accesibilidad. Cambia radios, fuentes y paleta para escapar del look por defecto — el shadcn sin tocar es un tipo de slop.

**React / Next.js**: componentes de servidor por defecto en App Router; `next/font` para fuentes (evita CLS); `next/image` con `sizes`. Estados de carga con `loading.tsx`/Suspense y error con `error.tsx`.

**Vue / Nuxt**: `<script setup>`, estilos `scoped` o el sistema del repo; Nuxt UI se tematiza desde `app.config`.

**Svelte / SvelteKit**: transiciones nativas (`svelte/transition`) con `prefers-reduced-motion`; estilos con alcance por componente.

**Astro**: HTML estático por defecto, islas solo donde hay interacción; ideal para Persuadir y Leer.

**HTML suelto**: un archivo autocontenido con CSS moderno (custom properties, grid, `clamp()`, container queries), fuentes de Google Fonts con preconnect, sin frameworks si no hacen falta.

**Animación web**: CSS primero; View Transitions API para cambios de vista; una librería (Motion, GSAP) solo si la coreografía lo exige y ya justifica su peso.

## Nativo
**iOS (SwiftUI) — Human Interface Guidelines**: tipografía del sistema con Dynamic Type (`.font(.body)` etc.) salvo marca fuerte; objetivos ≥ 44pt; navegación con `NavigationStack`, tab bar para 3–5 secciones; materiales del sistema para profundidad; SF Symbols como iconos; respeta modo oscuro y "Reducir movimiento".

**Android (Jetpack Compose) — Material 3**: esquema de color dinámico o derivado de la marca con roles (primary, surface, on-surface…); objetivos ≥ 48dp; tipografía por roles (display, headline, title, body, label); elevación tonal; iconos Material Symbols; soporta tamaños de fuente del sistema.

**Flutter**: `ThemeData` con `ColorScheme.fromSeed` como base y extensiones de tema para tokens propios; `MediaQuery`/`LayoutBuilder` para responsive; `Semantics` para accesibilidad.

**React Native / Expo**: tokens en un módulo de tema, `Pressable` con feedback, `accessibilityLabel`/`accessibilityRole`, áreas seguras con `react-native-safe-area-context`, respeta `AccessibilityInfo.isReduceMotionEnabled`.

**Escritorio (WPF, WinUI, Electron, Tauri)**: densidad mayor que móvil, atajos de teclado visibles, menús contextuales, estados hover reales, ventanas redimensionables sin romper layout.

## Nativo en detalle
Activa el modo nativo cuando `PRODUCT.md` declare `## Plataforma: ios | android | adaptativa` o el stack lo indique (`aurix.py context`). El escáner es solo para web: en nativo la evaluación es de criterio + simulador.

**iOS**
- Tipografía: SF Pro con estilos de texto (`.largeTitle` → `.caption2`) y Dynamic Type hasta los tamaños de accesibilidad; fuente de marca solo en titulares y con `relativeTo:` para que escale.
- Layout: márgenes de lectura, áreas seguras, `NavigationStack`, tab bar 3–5 pestañas con icono + etiqueta, hojas (`.sheet`) con detents, menús contextuales.
- Color: colores semánticos del sistema (`.label`, `.secondaryLabel`, `.systemBackground`) + un tinte de marca; claro/oscuro y alto contraste.
- Movimiento: animaciones con resortes del sistema; respeta "Reducir movimiento" y "Reducir transparencia".
- Háptica para confirmaciones y errores, con moderación.

**Android (Material 3)**
- Roles de color (primary, on-primary, primary-container, surface, surface-container-*, outline) desde la semilla de marca o color dinámico.
- Tipografía por roles (display/headline/title/body/label en L/M/S); respeta la escala de fuente del sistema.
- Navegación: barra inferior (3–5), rail en tablet, drawer en pantallas grandes; botón atrás predictivo.
- Formas por familia de componente; elevación tonal; ripple como feedback.
- Ventanas adaptativas: compacta < 600dp, media 600–839dp, expandida ≥ 840dp.

**Flutter / React Native (adaptativa)**
- Decide por plataforma lo que el usuario espera de su sistema (navegación, gestos de atrás, selectores de fecha); comparte marca, tokens y contenido.
- Tokens en un tema único (`ThemeData` + `ThemeExtension`; módulo de tema en RN) generado desde DESIGN.md.

## Verificación por plataforma
- Web: navegador a 375 / 768 / 1280 / 1440 px, teclado, `slop_scan.py`.
- Nativo: el escáner es solo para web; verifica con simulador/emulador, tamaño de texto máximo, modo oscuro y lector de pantalla (VoiceOver/TalkBack) cuando sea posible. Si no hay simulador disponible, dilo en la entrega.
