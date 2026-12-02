# Layout, espacio y profundidad

Comando: `/aurix layout`. Diagnostica la estructura antes de mover cajas.

## Diagnóstico
- **Prueba del entrecerrado**: desenfoca la vista (o entrecierra los ojos). Deben leerse en orden: lo primario, lo secundario y los grupos principales. Si no, el problema es de jerarquía, no de detalle.
- ¿La topología coincide con el contenido? Lista → lista; comparación → tabla; narrativa → columna; colección visual → rejilla.
- ¿La densidad coincide con la frecuencia de uso? Herramienta diaria → densa; página que se visita una vez → aireada.

## Espacio
- Escala documentada: base 4 (4, 8, 12, 16, 24, 32, 48, 64, 96). La base 4 da pasos intermedios que una escala solo de 8 no tiene.
- Proximidad antes que contenedores: agrupa con espacio antes de dibujar cajas.
- Ritmo: intervalos estrechos dentro de grupos, generosos entre grupos y secciones.
- Más espacio encima de un encabezado que debajo.
- `gap` para el ritmo entre hermanos; evita márgenes que compiten.
- Ancho de contenedor: prosa 65–75ch; aplicaciones 1200–1440px; nunca líneas de texto a todo el ancho de 1920px.

## Grid y alineación
- Grid explícito (12 columnas o el que pida el contenido); romperlo solo como gesto único e intencional.
- Alineación izquierda por defecto para lectura; centrado solo en bloques cortos.
- Alinea bordes ópticos (iconos con texto, números a la derecha en tablas).
- El orden del DOM y del foco = el orden visual.

## Contenedores
- Una sola capa de contenedor. Tarjetas dentro de tarjetas: no.
- La tarjeta es para objetos independientes y accionables; no para envolver cada párrafo.
- Rejillas de tarjetas idénticas icono+título+texto como estructura de página: evitar (ver anti-slop).

## Capas y z-index
- Escala de capas fija: base 0 · elevado 10 · sticky 20 · dropdown 30 · overlay 40 · modal 50 · toast 60.
- Overlays fuera de contenedores con `overflow: hidden`: usa `<dialog>`, `popover`, posición fija o portal.

## Profundidad
- Una lógica de elevación: sombras **o** bordes **o** luminosidad de superficie (mezclarlas con criterio, no al azar).
- Sombras con desplazamiento y desenfoque suave, en capas, teñidas del color del texto; nunca un halo de color sin desplazamiento.
- Profundidad solo cuando aclara estado (arrastrando, abierto) o jerarquía (modal sobre página).

## Objetivos táctiles
Aunque la marca visible sea pequeña, el área de toque mide ≥ 44×44px (padding o pseudo-elemento), con ≥ 8px entre objetivos.

## Verificación
Revisa ancho estrecho, intermedio, ancho, zoom 200 % y contenido localizado (+30 % de texto). `slop_scan.py --scope layout`.
