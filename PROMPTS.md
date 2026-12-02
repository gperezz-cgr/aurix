# Prompts útiles para Aurix

Prompts listos para copiar y adaptar. Están escritos con `/aurix`; en Codex cambia `/aurix` por `$aurix`. Con el subagente de Claude Code usa `@aurix`, o `@agent-aurix:aurix` si lo instalaste como plugin.

**Consejo:** cuanto más concreto sea el *sujeto* (qué es, para quién, dónde vive), más propio será el diseño. "Una landing" da un resultado promedio; "la landing de una bodega familiar del Valle del Maule que vende por suscripción" da algo con mundo propio.

---

## 1. Empezar

```text
/aurix
```
Revisa el proyecto y te recomienda los 2–3 comandos que más sentido tienen ahora.

```text
/aurix contexto
```
Te entrevista y escribe `PRODUCT.md` (sujeto, audiencia, trabajo principal, principios y anti-referencias). Hazlo una vez por proyecto: todo lo demás sale mejor.

```text
/aurix forma una app para que los vecinos de un edificio compartan herramientas
```
Solo descubrimiento: preguntas, brief de 7 partes y nada de código hasta que lo confirmes.

---

## 2. Crear algo nuevo

```text
/aurix crear landing para una bodega familiar de vinos naturales del Valle del Maule. Venden por suscripción mensual a gente de 30–45 años en Santiago. Quiero que se sienta artesanal y de campo, no de lujo.
```

```text
/aurix crear dashboard de operaciones para una empresa de logística de última milla. Lo usan supervisores 8 horas al día en monitores grandes. Prioridad: ver retrasos de un vistazo. Densidad 8, movimiento 2.
```

```text
/aurix crear portafolio para una ilustradora de libros infantiles. Que sea de otro mundo: intensidad ultra, variación 9.
```

```text
/aurix crear página de precios con 3 planes (Básico, Equipo, Empresa) para una herramienta de facturación electrónica para pymes chilenas.
```

```text
/aurix crear formulario de inscripción de 4 pasos para un curso online, con validación, guardado automático y estados de error claros.
```

```text
/aurix crear pantalla de onboarding para una app de finanzas personales en React Native. Plataforma iOS y Android.
```

---

## 3. Sistema de diseño

```text
/aurix sistema "clínica dental familiar en Concepción" -p "Sonríe Sur"
```
Genera `DESIGN.md`, tokens CSS y JSON y una vista previa, con la paleta en claro y oscuro y el contraste verificado.

```text
/aurix documentar
```
Lee el código existente y escribe `DESIGN.md` con lo que ya se está usando de verdad: colores, tipografías, espacios y componentes.

```text
/aurix extraer
```
Encuentra botones, tarjetas y colores repetidos con pequeñas diferencias y los consolida en el sistema.

---

## 4. Revisar lo que ya existe

```text
/aurix criticar src/app/page.tsx
```
Juicio de diseño puntuado sobre 40, con personas, prioridades P0–P3 y comandos sugeridos. Guarda el informe en `.aurix/critique/`.

```text
/aurix auditar
```
Auditoría técnica sobre 20: accesibilidad, rendimiento, theming y responsive, con evidencia.

```text
/aurix criticar la página de checkout pensando en un usuario mayor que compra por primera vez desde el celular
```

```text
/aurix ¿por qué esta pantalla se ve genérica? Dime las 3 cosas que más la delatan como hecha por IA.
```

---

## 5. Mejorar y pulir

```text
/aurix pulir
```
Pasada final: detalles de navegador, estados, alineaciones, y quitar un accesorio que sobra.

```text
/aurix audaz el hero de la home se ve tímido, dale carácter sin cambiar la marca
```

```text
/aurix sereno el dashboard tiene demasiado color y ruido; bájalo sin perder jerarquía
```

```text
/aurix destilar la página de configuración: tiene 40 opciones y nadie entiende nada
```

```text
/aurix tipografia la jerarquía de los artículos del blog no se lee; propón un sistema mejor
```

```text
/aurix colorear la app es toda gris; necesito color con estrategia, no decoración
```

```text
/aurix clarificar revisa los textos de los errores y botones del formulario de registro
```

```text
/aurix deleite agrega personalidad a los estados vacíos y al mensaje de éxito, sin infantilizar
```

---

## 6. Movimiento

```text
/aurix animar la apertura del menú lateral y el cambio entre pestañas
```

```text
/aurix animar oportunidades
```
Solo lectura: dónde el movimiento ayudaría, y qué debe quedarse quieto.

```text
/aurix animar quitar todo se mueve demasiado, deja solo lo que se gana su lugar
```

```text
/aurix animar revisar los cambios de esta rama
```
Revisión estricta con una tabla de antes, después y por qué, que termina en APROBAR o BLOQUEAR.

```text
/aurix animar plan
```
Audita todo el movimiento del repositorio y escribe planes con valores exactos, listos para delegar.

```text
/aurix animar quiero que la tarjeta del producto se convierta en la página de detalle al hacer clic
```

---

## 7. Móvil, táctil y gestos

```text
/aurix adaptar el dashboard para tablet y celular; en móvil lo más importante es aprobar pedidos
```

```text
/aurix nativo en iPhone la página hace zoom al tocar el buscador y la barra inferior queda bajo el indicador de inicio
```

```text
/aurix gestos convierte el modal de filtros en una hoja inferior que se cierre deslizando hacia abajo
```

```text
/aurix gestos tarjetas descartables tipo "me interesa / no me interesa" para una app de empleos
```

---

## 8. Robustez y datos reales

```text
/aurix estresar la tabla de clientes y la tarjeta de perfil
```
Prueba con nombres larguísimos, árabe, emoji, montos enormes y listas vacías, y corrige lo que se rompe.

```text
/aurix endurecer el flujo de pago: errores de red, doble clic, sesión expirada y mensajes por cada código HTTP
```

```text
/aurix fundamentos ¿qué le falta a este sitio para salir a producción?
```

---

## 9. Variantes y prototipos

```text
/aurix variantes hero 3
```

```text
/aurix variantes tarjeta de precio 4 audaz
```

```text
/aurix variantes navegación principal 3, cambiando la topología del layout
```
Con servidor de desarrollo verás una variante a la vez a tamaño real: cambias con las teclas 1–9 y compartes la elegida con `?v=2`.

---

## 10. Librerías

```text
/aurix librerias necesito reordenar tareas en un kanban con soporte de teclado
```

```text
/aurix librerias ¿qué uso para toasts en Next.js? Ya tengo Radix instalado.
```

```text
/aurix librerias ¿necesito una librería para animar este acordeón o basta con CSS?
```

---

## 11. Aprender tu gusto

```text
/aurix aprender
```
Al cerrar una sesión en la que corregiste cosas ("sin sombras", "botones más compactos"), las convierte en reglas en `DESIGN.md`, siempre con tu confirmación.

```text
/aurix aprender podar
```
Revisa las reglas guardadas y propone quitar las obsoletas o duplicadas.

---

## 12. Flujos completos

```text
/aurix construye la sección de reseñas de producto de principio a fin: crear → variantes → estresar → animar revisar → pulir
```

```text
/aurix mejora la página de inicio actual: criticar → animar quitar → pulir, y al final guarda lo que aprendiste de mis correcciones
```

```text
/aurix lleva la app de reservas al móvil: adaptar → nativo → gestos → estresar
```

---

## 13. Ajustes útiles en cualquier prompt

| Agrega | Efecto |
|---|---|
| `intensidad ligera` | Lo pedido con proceso mínimo |
| `intensidad ultra` | Cuestiona el brief antes de construir |
| `variación 1–10` | Convencional ↔ experimental |
| `movimiento 1–10` | Estático ↔ coreografiado |
| `densidad 1–10` | Aireado ↔ denso |
| `usa nuestra marca: #0B3D91 y la fuente IBM Plex` | El brief manda: Aurix lo respeta al pie de la letra |
| `sin tocar la lógica` | Solo cambios visuales |
| `solo dime qué cambiarías` | Evalúa sin editar |

---

## 14. Scripts directos (sin agente)

```bash
python scripts/aurix.py system "estudio de yoga en Valparaíso" -p "Mar y Cerro" --out ./design --tokens both --preview
python scripts/aurix.py search "tipografía para un diario regional" -d font
python scripts/aurix.py search "gráfico para comparar ventas por región"
python scripts/aurix.py stress --fields name,email,price
python scripts/slop_scan.py src/ --design DESIGN.md
python scripts/contrast.py --matrix "#FAF7F2" "#1C1917" "#9A3412"
```
