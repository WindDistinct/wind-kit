# Reglas backend (FastAPI)

- Entorno: Windows. Ejecutar Python siempre con el lanzador `py` (`py -m pytest`, `py -m pip ...`).
- Tests: `<completar>` · Lint: `<completar>`
- Estructura y patrones: `.claude/reglas/arquitectura.md` (proyectos nuevos) o `docs/contexto/convenciones.md` (existentes).
- Validar toda entrada con modelos Pydantic; nada de `dict` sin tipar en endpoints. Schemas de entrada y salida separados.
- SQL solo vía ORM o consultas parametrizadas; jamás f-strings en SQL. Consultas a MongoDB sin construir filtros con datos del usuario sin validar.
- Autenticación y autorización como dependencias explícitas en cada router/endpoint, también a nivel de recurso.
- CORS con orígenes explícitos; nunca `*` con credenciales.
- Endpoints `async` solo con librerías async; no bloquear el event loop con I/O síncrono.
- Listados siempre paginados. Claves de Redis siempre con TTL.
