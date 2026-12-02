# DESIGN.md — <Nombre del producto>

> Memoria de diseño del proyecto. La leen todas las sesiones antes de tocar UI. Actualízala cuando cambie una decisión, no en cada edición.

## Producto
- **Sujeto:** <qué es y en qué mundo vive>
- **Audiencia:** <quién lo usa y en qué contexto>
- **Trabajo principal:** <la tarea que debe resultar fácil>
- **Modo dominante:** Persuadir | Operar | Leer | Vivir
- **Plataforma y stack:** <web Next.js + Tailwind, iOS SwiftUI…>

## Dirección
- **Concepto:** <una frase>
- **El gesto:** <el único elemento audaz>
- **Anti-referencias:** <looks que NO queremos>
- **Diales:** variación N · movimiento N · densidad N
- **Estrategia de color:** contenida | comprometida | paleta completa | inmersiva
- **Escena de uso (decide claro/oscuro):** <una frase>

### Contrato de dirección (~150 palabras; nunca se copia al código)
- **TESIS:** …
- **MUNDO PROPIO:** …
- **HISTORIA:** …
- **PRIMER VIEWPORT:** …
- **FORMA:** …
- **CIERRE:** Está terminado cuando …

## Tokens
### Color
| Rol | Claro | Oscuro | Contraste verificado |
|---|---|---|---|
| fondo | #… | #… | — |
| superficie | #… | #… | — |
| texto | #… | #… | N:1 sobre fondo |
| texto-atenuado | #… | #… | N:1 |
| acento | #… | #… | N:1 |
| éxito / aviso / error | #… | #… | N:1 |

### Tipografía
- Display: <familia, pesos>
- Texto: <familia, pesos>
- Datos/código: <familia>
- Escala: <ratio> → <tamaños>
- Interlineado: cuerpo N, titulares N · Medida: N ch

### Espacio, forma y profundidad
- Escala: 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 96
- Radios: <valores>
- Elevación: <lógica y valores>

### Movimiento
- Duraciones: micro N ms · componente N ms · página N ms
- Curvas: entrada <cubic-bezier> · salida <cubic-bezier>
- Momento coreografiado: <cuál>
- Reduced motion: <qué se reemplaza>

## Componentes
- Librería base: <la del repo>
- Reglas: <botón primario único por vista, etc.>

## Copy
- Voz: <tono>
- Nombres de acción canónicos: <Guardar, Crear proyecto…>

## Excepciones por página
### Página: <nombre>
<solo lo que difiere del maestro>

## Reglas de gusto
> Aprendidas de correcciones del usuario (`/aurix aprender`). Tienen la fuerza del brief.
- <regla en imperativo> — <alcance> — corrección del AAAA-MM-DD — <razón confirmada>

## Decisiones (registro)
- AAAA-MM-DD — <decisión> — <por qué> — <qué cuesta si es errónea>
