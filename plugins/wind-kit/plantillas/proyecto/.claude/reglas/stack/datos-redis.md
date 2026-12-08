# Redis

> Anexo del kit para proyectos que usan Redis. No lo edites: los ajustes del proyecto van en `CLAUDE.md` ("Ajustes del proyecto").

## Reglas
- Como caché: toda clave con TTL y con un prefijo por módulo (`pedidos:resumen:{id}`).
- Si Redis falla, el sistema sigue funcionando sin caché y lo registra en el log.

## Tests
- Servicio `redis-test` de `docker-compose.test.yml`; los tests se conectan con `TEST_REDIS_URL`.

## Migraciones
Complementa `.claude/reglas/migraciones.md`.
- Si cambia el formato de un valor o de una clave, cambia el prefijo de versión (`pedidos:v2:...`) en lugar de reinterpretar datos viejos.

## Checklist de revisión
- [ ] Datos: claves nuevas con TTL y prefijo; un cambio de formato usa un prefijo de versión nuevo.
