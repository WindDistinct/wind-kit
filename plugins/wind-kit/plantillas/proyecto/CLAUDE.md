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
  **Excepción, cambio trivial:** si no altera comportamiento ni interfaz (error de tipeo, texto, comentario, formato, renombrar algo local), descríbelo en una frase, espera mi OK y aplícalo sin ticket ni plan. Si cambia comportamiento, aunque sea una línea, no es trivial: aplica TDD. Ante la duda, no es trivial.
- **Al terminar cada paso, explica** qué cambió, por qué y qué verificar.
- **No agregues dependencias** sin preguntar y justificar.
- **No toques** nada fuera del alcance acordado; anótalo en el ticket.
- Antes del PR, sugiere la verificación según el cambio: `/wind-kit:revisar` y `/wind-kit:probar` siempre; `/wind-kit:verificar` completo si toca autenticación, permisos, entradas externas, dependencias, esquema de datos o consultas, o si supera ~200 líneas. No corrijas hallazgos de los subagentes sin aprobación.

## Reglas
@.claude/reglas/tdd.md
@.claude/reglas/seguridad.md
@.claude/reglas/git-github.md
@.claude/reglas/tickets.md

**Stack** (reglas, tests y arquitectura de referencia de cada tecnología):
<completar: un import por anexo de `.claude/reglas/stack/` que aplique, p. ej. `@.claude/reglas/stack/frontend-react.md`. En un monorepo, cada anexo se importa en el `CLAUDE.md` de su carpeta, no aquí.>

La arquitectura de referencia de los anexos aplica a proyectos y módulos nuevos. En proyectos con otra estructura manda la existente (ver `docs/contexto/convenciones.md`).

**Migraciones:** antes de planificar cualquier cambio en modelos, tablas, colecciones o formato de datos persistidos, lee `.claude/reglas/migraciones.md`. Los cambios destructivos requieren aprobación explícita.

**Archivos del kit:** no puedes modificar `.claude/settings*.json`, `.claude/wind-kit.json` ni los archivos del plugin instalado. `.claude/reglas/` y `docs/checklist-revision.md` son del kit: no se editan en el proyecto, los actualiza `/wind-kit:actualizar-kit`. Las excepciones del proyecto van en "Ajustes del proyecto" (abajo), con confirmación: propón el cambio y explica por qué. Los comandos, subagentes y el hook de protección vienen del plugin **wind-kit** y se cambian en su propio repo.

## Ajustes del proyecto
Excepciones y precisiones a las reglas del kit para este proyecto. Mandan sobre `.claude/reglas/`.
- <completar o dejar vacío: p. ej. "Los nombres de código y tests van en inglés".>

## Contexto del proyecto
@docs/contexto/INDICE.md

- El índice es tu punto de partida. Abre `arquitectura.md`, `glosario.md`, `convenciones.md` o `decisiones/` **solo cuando la tarea lo requiera**, antes de explorar el código.
- Usa los términos del glosario al nombrar código y al conversar.
- Si el contexto contradice el código, el código manda: avisa para ejecutar `/wind-kit:actualizar-mapa`. No edites `docs/contexto/` por tu cuenta.

## Dónde está cada cosa
| Qué | Dónde |
|---|---|
| Reglas, principios y TDD (del kit) | `.claude/reglas/` |
| Reglas, tests y arquitectura de referencia por tecnología (del kit) | `.claude/reglas/stack/` |
| Bases de datos para tests (si el proyecto tiene) | `docker-compose.test.yml` |
| Comandos (`/wind-kit:...`), subagentes (`wind-kit:...`), hook de protección y plantillas | Plugin **wind-kit** (versión instalada en `.claude/wind-kit.json`) |
| Tickets personales | `.claude/tickets/` |
| Conocimiento del proyecto | `docs/contexto/` |
| Checklist de revisión | `docs/checklist-revision.md` |
| CI y revisión antes del commit | `.github/workflows/verificar.yml` · `.pre-commit-config.yaml` |
| Manual para personas | `MANUAL.md` del repo wind-kit |
