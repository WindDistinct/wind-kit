# Cambios de esquema y migraciones

> Léelo **antes de planificar** cualquier cambio en modelos ORM, tablas, colecciones de MongoDB o formato de claves de Redis.
> Las migraciones son de los cambios más riesgosos: un error puede perder datos en producción sin que ningún test lo detecte.

## En el plan
- Todo cambio de esquema se declara explícitamente en el plan, con un paso propio.
- Clasifícalo como **seguro** (agregar tabla, agregar columna opcional o con valor por defecto, agregar índice) o **destructivo/riesgoso** (borrar o renombrar tabla o columna, cambiar tipo, agregar `NOT NULL` sin valor por defecto, borrar índices usados, cambiar claves únicas).
- Los cambios **destructivos o riesgosos** requieren mi aprobación explícita y una estrategia en fases (*expand → migrate → contract*):
  1. Agregar lo nuevo sin quitar lo viejo.
  2. Migrar los datos y desplegar código que use lo nuevo.
  3. En otro ticket, quitar lo viejo cuando nada lo use.

## PostgreSQL (herramienta de migraciones del proyecto, p. ej. Alembic)
- Las migraciones autogeneradas son un borrador: **revísalas línea por línea** y muéstrame qué hace cada operación. Las herramientas suelen confundir un renombrado con "borrar + crear", lo que pierde datos.
- Toda migración tiene **ida y vuelta** (`upgrade`/`downgrade`). Si la vuelta no puede restaurar datos, dilo en la migración y en el plan.
- **Nunca modifiques una migración ya aplicada** (mergeada en `main` o desplegada). Los cambios van en una migración nueva.
- Separa cambios de estructura y migraciones de datos en archivos distintos.
- Prueba contra la BD de tests: `upgrade` → `downgrade` → `upgrade` sin errores.
- Advierte si la operación puede bloquear una tabla grande (índices, cambios de tipo) y propón la alternativa (p. ej. `CREATE INDEX CONCURRENTLY`).

## MongoDB
- No hay migraciones automáticas: documenta el cambio de estructura de los documentos en el ticket y, si es relevante, en un ADR.
- Durante la transición, el código debe tolerar documentos con la forma vieja y la nueva.
- Los scripts de actualización masiva deben ser **idempotentes** (ejecutarlos dos veces da el mismo resultado) y se prueban primero contra la BD de tests.

## Redis
- Si cambia el formato de un valor o de una clave, cambia el prefijo de versión (`pedidos:v2:...`) en lugar de reinterpretar datos viejos.

## Siempre
- Ninguna migración ni script se ejecuta contra bases de datos de desarrollo compartidas, staging o producción. Eso lo hace la persona.
