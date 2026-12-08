# Principios de desarrollo

Aplican a todo el trabajo, lo haga una persona o el agente. `CLAUDE.md` tiene el resumen; aquí está el detalle.

## Orden de prioridad
Cuando dos principios chocan, manda el que está más arriba:

**Seguridad > Corrección > Claridad > Mínimo código > Performance**

Ejemplo: si la solución más corta omite una verificación de permisos, se agrega la verificación aunque sume código. Cuando el conflicto no se resuelve con este orden, se pregunta.

---

## 1. Nunca asumir: preguntar y validar el alcance
- Antes de planificar, el agente **resume con sus palabras el requerimiento y el alcance, y espera tu confirmación**.
- Ante una ambigüedad pregunta, en una sola tanda y con opciones concretas cuando sea posible.
- Si durante la implementación necesita tocar algo fuera del alcance acordado, **se detiene y pregunta**.
- **Puede decidir solo:** detalles internos que no cambian comportamiento ni interfaz, como nombres de variables locales o el orden del código dentro de una función, siempre siguiendo las convenciones.
- **Siempre pregunta:** comportamiento, interfaces (endpoints, firmas públicas, props), modelo de datos, dependencias, estructura de archivos, manejo de errores visible al usuario y cualquier cosa fuera del ticket.

## 2. Menos es más
La solución correcta es la que resuelve el problema con **la menor cantidad de código, sin crear problemas nuevos**.
- **No duplicar:** antes de escribir, buscar si ya existe una función, componente, validador o utilidad que resuelva lo mismo. Si existe, reutilizarla.
- **Sin problemas nuevos:** antes de modificar algo, identificar quién más lo usa (buscar referencias) y qué podría romperse. El plan incluye esa evaluación de impacto.
- Se corre **toda** la suite de tests, no solo los nuevos.
- Menos código no significa código críptico (ver principio 4) ni omitir validaciones (ver principio 3).

## 3. Seguro por defecto
- Todo se deniega salvo permiso explícito: endpoints protegidos por defecto, CORS cerrado, campos de respuesta elegidos uno a uno (nunca devolver el modelo completo).
- Mínimo privilegio: cada usuario, servicio y token accede solo a lo que necesita.
- La entrada externa no es confiable hasta validarla.

## 4. Claro antes que ingenioso
- El código debe entenderlo alguien que no lo escribió, sin explicación adicional.
- Nombres que digan qué es o qué hace, en los términos del glosario.
- Sin trucos: comprehensions anidadas, operadores encadenados o metaprogramación que obliguen a releer.
- Si hace falta un comentario para explicar *qué* hace el código, probablemente hay que reescribirlo. Los comentarios explican *por qué*.

## 5. Consistencia con lo existente
- Los patrones del repo (`docs/contexto/convenciones.md`) mandan sobre las preferencias del agente.
- Si un patrón existente parece malo, se propone cambiarlo (con un ADR); no se introduce uno distinto por cuenta propia.

## 6. Fallar de forma visible
- Nunca silenciar errores (`except: pass`, `catch {}` vacío, valores por defecto que ocultan fallos).
- Validar en los bordes del sistema (entrada de la API, formularios, integraciones externas) y confiar dentro.
- Errores claros para quien los recibe: el cliente recibe un mensaje útil y sin detalles internos; los logs reciben el detalle.

## 7. TDD: test rojo primero
- Cada criterio de aceptación del ticket se convierte en al menos un test **antes** de implementar.
- Ciclo: escribir el test → **verlo fallar** por la razón correcta → implementar lo mínimo para que pase → refactorizar con los tests en verde.
- Un test que nunca se vio fallar no prueba nada.
- Corregir un bug empieza con un test que lo reproduce.

## 8. Si no lo explicas, no se mergea
- Tu comprensión del cambio es parte de la definición de terminado.
- Antes del PR: `/wind-kit:explicar` y responder sus preguntas sin ayuda. La sección "Qué cambia" del PR la escribes tú.

## 9. Medir antes de optimizar
- Solo se optimiza con evidencia: una consulta lenta medida, un endpoint con tiempos reales, un perfil.
- Las excepciones son los problemas evidentes por diseño (consultas N+1, listados sin paginar), que se corrigen sin medir.
- Toda optimización indica cuánto mejoró y cómo se midió.

## 10. Cambios pequeños y reversibles
- Cada paso del plan deja el sistema funcionando y con los tests en verde.
- Un commit por paso, para poder revertir sin arrastrar otros cambios.
- Cambios de esquema de base de datos con migración de ida y de vuelta.
