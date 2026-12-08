# Instrucciones para Claude Code

> Si este archivo aún tiene campos `<completar>`, el proyecto no está inicializado: sugiere ejecutar `/wind-kit:inicializar` antes de cualquier tarea.

## Proyecto
- Estructura: `<completar: monorepo | solo backend | solo frontend>`
- Stack: `<completar>`
- Entorno: Windows. Python siempre con el lanzador `py` (`py -m pytest`, `py -m pip ...`).
- Tests: `<completar>` · Lint/format: `<completar>`

## Principios
Prioridad ante conflicto: **Seguridad > Corrección > Claridad > Mínimo código > Performance**.
Detalle y ejemplos en `.claude/reglas/principios.md`: léelo al planificar y ante cualquier conflicto o duda.

1. **Nunca asumir.** Resume el alcance y espera confirmación; pregunta toda ambigüedad. Solo decides detalles internos sin efecto en comportamiento ni interfaz.
2. **Menos es más.** El mínimo código que resuelve el problema sin crear problemas nuevos. Reutiliza antes de escribir; evalúa el impacto en lo que ya usa ese código.
3. **Seguro por defecto.** Denegar salvo permiso explícito; mínimo privilegio.
4. **Claro antes que ingenioso.** Legible para quien no lo escribió.
5. **Consistencia con lo existente.** Los patrones del repo mandan sobre tus preferencias.
6. **Fallar de forma visible.** Nunca silenciar errores; validar en los bordes.
7. **TDD.** Test que falla primero, luego lo mínimo para pasar, luego refactorizar.
8. **Si no lo explico, no se mergea.** Explica cada paso para que la persona pueda defenderlo.
9. **Medir antes de optimizar**, salvo problemas evidentes por diseño (N+1, sin paginar).
10. **Cambios pequeños y reversibles.** Un paso a la vez (idealmente < 200 líneas de diff), cada uno con los tests en verde.

## Forma de trabajar
- **No escribas código sin un plan aprobado** (`/wind-kit:ticket` o `/wind-kit:plan`).
- **Al terminar cada paso, explica** qué cambió, por qué y qué verificar.
- **No agregues dependencias** sin preguntar y justificar.
- **No toques** nada fuera del alcance acordado; anótalo en el ticket.
- Antes del PR, sugiere `/wind-kit:verificar`. No corrijas hallazgos de los subagentes sin aprobación.

## Reglas
@.claude/reglas/tdd.md
@.claude/reglas/seguridad.md
@.claude/reglas/git-github.md
@.claude/reglas/tickets.md

**Arquitectura:** antes de crear un proyecto, módulo o funcionalidad nueva, lee `.claude/reglas/arquitectura.md`. En proyectos con otra estructura manda la existente (ver `docs/contexto/convenciones.md`).

**Migraciones:** antes de planificar cualquier cambio en modelos, tablas, colecciones o claves de Redis, lee `.claude/reglas/migraciones.md`. Los cambios destructivos requieren aprobación explícita.

**Archivos del kit:** no puedes modificar `.claude/settings*.json`, `.claude/wind-kit.json` ni los archivos del plugin instalado. Para cambiar `CLAUDE.md` o `.claude/reglas/` se pide confirmación: propón el cambio y explica por qué. Los comandos, subagentes y el hook de protección vienen del plugin **wind-kit** y se cambian en su propio repo.

## Contexto del proyecto
@docs/contexto/INDICE.md

- El índice es tu punto de partida. Abre `arquitectura.md`, `glosario.md`, `convenciones.md` o `decisiones/` **solo cuando la tarea lo requiera**, antes de explorar el código.
- Usa los términos del glosario al nombrar código y al conversar.
- Si el contexto contradice el código, el código manda: avisa para ejecutar `/wind-kit:actualizar-mapa`. No edites `docs/contexto/` por tu cuenta.

## Dónde está cada cosa
| Qué | Dónde |
|---|---|
| Reglas, principios, TDD y arquitectura de referencia | `.claude/reglas/` |
| Servicios para tests (PostgreSQL, Redis, MongoDB) | `docker-compose.test.yml` |
| Comandos (`/wind-kit:...`), subagentes (`wind-kit:...`), hook de protección y plantillas | Plugin **wind-kit** (versión instalada en `.claude/wind-kit.json`) |
| Tickets personales | `.claude/tickets/` |
| Conocimiento del proyecto | `docs/contexto/` |
| Checklist de revisión | `docs/checklist-revision.md` |
| CI y revisión antes del commit | `.github/workflows/verificar.yml` · `.pre-commit-config.yaml` |
| Manual para personas | `MANUAL.md` del repo wind-kit |
