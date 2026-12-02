# Reglas UX por prioridad

Índice rápido para revisar cualquier pantalla, ordenado por impacto. Úsalo como checklist en la Fase 5 y en auditorías. El detalle de cada dominio está en su referencia.

## 1. Accesibilidad — crítica
- Contraste 4.5:1 texto, 3:1 grande/UI, 7:1 AAA · foco visible 2–3px · nada solo por color
- Nombres accesibles en iconos-botón · `alt` correcto · `lang` · encabezados sin saltos · skip link
- Teclado completo, orden lógico, Escape cierra, foco no tapado por elementos fijos (WCAG 2.2)
- Objetivos ≥ 24px CSS (mínimo WCAG 2.5.8), recomendado 44/48 · alternativa a arrastrar
- Reduced-motion · texto dinámico/zoom 200 % · ayuda consistente · no pedir dos veces el mismo dato · autenticación sin acertijos
- Contenido que cambia solo: pausable; actualizaciones anunciadas con `aria-live` moderado

## 2. Toque e interacción — crítica
- 44×44pt iOS / 48×48dp Android, ≥ 8px entre objetivos · nada depende de hover
- Feedback al pulsar < 100 ms · botones con estado de carga · `touch-action: manipulation`
- Gestos estándar, sin conflicto con gestos del sistema, con alternativa visible · umbral de arrastre
- Áreas seguras · sin precisión fina requerida · `cursor: pointer` en lo clicable

## 3. Rendimiento — alta
- AVIF/WebP + `srcset` + dimensiones · lazy-load bajo el pliegue · fuentes con `swap` y precarga solo crítica
- CSS crítico · división del bundle · terceros con `defer` · sin saltos de layout
- Listas > 50 ítems complejos virtualizadas · ~16 ms por frame · skeleton en esperas > 1 s
- Debounce/throttle · estrategia offline y de red lenta

## 4. Selección de estilo — alta
- Estilo coherente con el sujeto (`aurix.py system`) · consistencia en todas las pantallas
- Iconos SVG de un set y un grosor, nunca emoji · efectos que pertenecen al estilo
- Una acción primaria por pantalla · elevación consistente · claro/oscuro emparejados
- Blur solo con propósito · controles del sistema donde el usuario los espera

## 5. Layout y responsive — alta
- `viewport` correcto sin bloquear zoom · mobile-first · breakpoints consistentes
- Cuerpo ≥ 16px en móvil · medida 35–60 móvil / 60–75 escritorio · sin scroll horizontal
- Escala de espacio 4/8 · contenedor máx. ~1200–1440 · escala de z-index fija
- Elementos fijos no tapan contenido · `dvh` en vez de `vh` · orientación horizontal
- Chips/etiquetas que se desbordan: envuelven o muestran `+n`

## 6. Tipografía y color — media
- Interlineado 1.5–1.7 · medida 65–75 · escala definida (p. ej. 12/14/16/18/24/32…)
- Pesos: titulares 600–700, etiquetas 500, cuerpo 400 · números tabulares en datos
- Colores semánticos con rol · pares accesibles en ambos temas · truncado con estrategia
- Tokens largos (URLs, IDs) se parten: `overflow-wrap: anywhere`

## 7. Animación — media
- Duración por propósito (ver `motion.md`) · 1–2 elementos animados clave por vista
- Solo transform/opacity · salida ≈ 60–70 % de la entrada · escalonado 30–50 ms
- Feedback de presión 0.95–0.98 · interrumpible · nunca bloquea · dirección coherente con la navegación
- Sin opacidades intermedias que se queden bajo 0.2 · modales con entrada/salida consistentes

## 8. Formularios y feedback — media
- Etiquetas visibles · error junto al campo y resumen al enviar · validar al salir del campo
- Tipo de teclado y autocompletado · permitir pegar · conservar lo escrito · formatos flexibles
- Indicador de obligatorios · ayuda antes del error · deshacer antes que confirmar
- Toasts 3–6 s con `aria-live` · guardado automático en formularios largos · aviso de cambios sin guardar
- Envío no deshabilitado de antemano · IME: no enviar durante la composición

## 9. Navegación — alta
- Barra inferior ≤ 5 destinos en móvil · lateral en ≥ 1024px · estado activo claro
- Atrás predecible y con estado preservado · enlaces profundos · breadcrumbs con ≥ 3 niveles
- Foco y anuncio al cambiar de ruta · no mezclar patrones · acciones destructivas separadas
- Navegación vacía (sin permisos) explicada

## 10. Gráficos y datos — baja (alta en dashboards)
- Ver `charts.md`: tipo correcto, leyenda o etiquetado directo, ejes legibles, tooltip accesible, tabla alternativa, estado vacío, formato numérico, contraste 3:1 en marcas.
