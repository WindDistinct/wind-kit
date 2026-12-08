# MongoDB

> Anexo del kit para proyectos que usan MongoDB. No lo edites: los ajustes del proyecto van en `CLAUDE.md` ("Ajustes del proyecto").

## Reglas
- No construir filtros de consulta con datos del usuario sin validar (inyección de operadores como `$where` o `$ne`).
- Si el proyecto usa también una BD relacional, documentar en `docs/contexto/arquitectura.md` qué datos viven en cada una y por qué (ADR).

## Tests
- Servicio `mongo-test` de `docker-compose.test.yml`; los tests se conectan con `TEST_MONGO_URL`.

## Migraciones
Complementa `.claude/reglas/migraciones.md`.
- No hay migraciones automáticas: documenta el cambio de estructura de los documentos en el ticket y, si es relevante, en un ADR.
- Durante la transición, el código debe tolerar documentos con la forma vieja y la nueva.
- Los scripts de actualización masiva deben ser **idempotentes** (ejecutarlos dos veces da el mismo resultado) y se prueban primero contra la BD de tests.

## Checklist de revisión
- [ ] Seguridad: filtros construidos solo con datos validados.
- [ ] Datos: el código tolera el formato viejo y el nuevo de los documentos; los scripts son idempotentes.
