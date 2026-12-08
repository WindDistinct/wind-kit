# PostgreSQL

> Anexo del kit para proyectos que usan PostgreSQL. No lo edites: los ajustes del proyecto van en `CLAUDE.md` ("Ajustes del proyecto").

## Reglas
- SQL solo vía ORM o consultas parametrizadas; jamás f-strings ni concatenación en SQL.

## Tests
- Servicio `postgres-test` de `docker-compose.test.yml`; los tests se conectan con `TEST_DATABASE_URL`.

## Migraciones
Complementa `.claude/reglas/migraciones.md`. Herramienta del proyecto, p. ej. Alembic.
- Las migraciones autogeneradas son un borrador: **revísalas línea por línea** y muéstrame qué hace cada operación. Las herramientas suelen confundir un renombrado con "borrar + crear", lo que pierde datos.
- Toda migración tiene **ida y vuelta** (`upgrade`/`downgrade`). Si la vuelta no puede restaurar datos, dilo en la migración y en el plan.
- Separa cambios de estructura y migraciones de datos en archivos distintos.
- Prueba contra la BD de tests: `upgrade` → `downgrade` → `upgrade` sin errores.
- Advierte si la operación puede bloquear una tabla grande (índices, cambios de tipo) y propón la alternativa (p. ej. `CREATE INDEX CONCURRENTLY`).

## Checklist de revisión
- [ ] Seguridad: SQL solo vía ORM o parámetros.
- [ ] Datos: cada migración se revisó línea por línea; no hay "borrar + crear" donde debía haber un renombrado.
