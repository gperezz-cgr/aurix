# Escritura de interfaz (UX writing)

Comando: `/aurix clarificar` (clarify). Las palabras existen para ayudar a entender: mínimas e intencionales. Conserva significado, terminología y voz; pregunta antes de cambiar afirmaciones de producto.

## Por cada estado, decide
1. El hecho que el usuario necesita. 2. La siguiente acción. 3. El contexto de apoyo (si hace falta). 4. El tono.

## Reglas
- Escribe desde el usuario, con nombres claros, nunca internos del sistema ("tu proyecto", no "entity_42").
- Voz activa, verbos simples, mayúscula solo inicial, sin relleno.
- Botones: verbo + objeto que nombre el **resultado** ("Guardar cambios", "Crear proyecto"), no el gesto ("Clic aquí") ni genéricos ("Enviar", "OK", "Sí/No").
- Una acción conserva su nombre en todo el flujo: "Publicar" → toast "Publicado".
- Destructivas: objeto + consecuencia ("Eliminar 3 facturas. No se puede deshacer.").
- Errores: qué falló, por qué (si se sabe) y qué hacer ahora. Sin culpar, sin disculpas excesivas, sin códigos internos como mensaje principal.
- Vacíos: qué es este lugar, por qué importa, el primer paso.
- Carga: nombra la operación real ("Importando 1 240 contactos…"); nunca inventes progreso.
- Etiquetas de formulario persistentes; la ayuda dice el formato antes del error, no después.
- Confirmaciones de éxito breves y específicas.
- Tono a la medida de la marca, pero nunca bromas sobre dinero, privacidad, salud o trabajo bloqueado.

## i18n
Frases completas traducibles (no concatenar fragmentos), variables con nombre, espacio para +30–40 %, plurales con reglas del idioma (`Intl.PluralRules`), un glosario corto de términos del producto.

## Microcopy de marketing (Persuadir)
- El titular dice qué hace el producto para quién, en concreto. Si podría estar en la web de cualquier competidor, reescríbelo.
- Prueba con cifras, nombres y casos verificables; nada de testimonios inventados.
- Evita los clichés de `anti-slop.md` ("desbloquea", "lleva tu X al siguiente nivel", "sin esfuerzo").

## Plantillas rápidas
- Error de red: "No pudimos guardar. Revisa tu conexión e inténtalo de nuevo." + [Reintentar]
- Sin resultados: "No hay resultados para «{q}». Prueba con otra palabra o [quita los filtros]."
- Primer uso: "Aquí verás tus facturas. [Crear la primera factura]"
- Permiso: "No tienes acceso a este proyecto. Pídeselo a {propietario}."
