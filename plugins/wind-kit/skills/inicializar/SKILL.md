---
disable-model-invocation: true
description: Instala y configura wind-kit en este repositorio antes de empezar a trabajar
---
Vas a preparar este repositorio para trabajar con wind-kit. **No escribas ningún archivo hasta que yo apruebe la propuesta del paso 3**, salvo la propia propuesta en `.claude/tickets/0-inicializacion.md`.

Las plantillas del proyecto están en `${CLAUDE_PLUGIN_ROOT}/plantillas/proyecto/` (misma estructura de carpetas que tendrá el repo) y las auxiliares en `${CLAUDE_PLUGIN_ROOT}/plantillas/`. La versión del plugin está en `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`.

**Archivos del plugin:** léelos con la herramienta Read. El hook bloquea los comandos Bash que mencionan la carpeta del plugin, salvo los de solo lectura sin encadenar (`cat`, `ls`, `grep`…) y el script de copia:

```sh
py -3 "${CLAUDE_PLUGIN_ROOT}/scripts/copiar-plantillas.py"                     # estado de cada plantilla, no escribe
py -3 "${CLAUDE_PLUGIN_ROOT}/scripts/copiar-plantillas.py" --copiar [archivos]  # copia (todas las nuevas si no indicas archivos)
```

Ejecútalo solo, sin combinarlo con otros comandos. Nunca sobrescribe archivos existentes ni crea los protegidos.

1. **Detecta** (sin modificar nada):
   - Si ya existe `.claude/wind-kit.json`, el kit ya está instalado: detente y sugiere `/wind-kit:actualizar-kit`.
   - Prerrequisitos: `gh auth status` (GitHub CLI autenticado), `py --version` y, si el proyecto tiene bases de datos, `docker compose version` (Docker Desktop). Si falta alguno, avísame cómo resolverlo.
   - Repo del marketplace wind-kit (para `.claude/settings.json`): léelo con Read en `~/.claude/plugins/known_marketplaces.json` (entrada `wind-kit`, campo `source`) y conviértelo a `dueño/repo` (p. ej. `https://github.com/WindDistinct/wind-kit.git` → `WindDistinct/wind-kit`).
   - Qué archivos de las plantillas **ya existen** en el repo (ejecuta el script de copia sin `--copiar`) (`CLAUDE.md`, `.claude/settings.json`, `.github/workflows/`, `.pre-commit-config.yaml`, `.github/pull_request_template.md`…). Nunca los sobrescribas: para cada uno propón cómo integrar el contenido.
   - ¿Es un proyecto nuevo o existente? Si es existente, ¿su estructura coincide con la arquitectura de referencia de los anexos que aplican? Si no coincide, la existente manda: descríbela en `convenciones.md`.
   - Estructura: ¿monorepo (backend + frontend) o un solo proyecto? ¿En qué carpetas?
   - Stack y versiones (Python/Node, framework, BD, ORM, librerías clave, gestor de paquetes). Con eso, qué **anexos** de `${CLAUDE_PLUGIN_ROOT}/plantillas/proyecto/.claude/reglas/stack/` aplican. Si una tecnología del proyecto no tiene anexo, dilo: sus reglas irán en `convenciones.md`.
   - Comandos de tests, lint y format (revisa `pyproject.toml`, `package.json`, `Makefile`, CI).
   - Tests actuales: herramientas, carpetas, cómo se conectan a la BD, si existe `docker-compose.test.yml`, y si hay Vitest/Jest y Playwright.
   - Si hay bases de datos: sus versiones en producción (busca en docker-compose, CI o documentación).
   - Convenciones visibles: estructura de routers y componentes, nombres, idioma de los comentarios.
   - Finales de línea: si existe `.gitattributes`, el valor de `git config core.autocrlf` y si el repo mezcla LF y CRLF (`git ls-files --eol`).
   - **Estado actual** (lo que la CI va a verificar desde el primer commit): ejecuta sobre el código tal como está lint, format, tests y auditoría de dependencias (`npm audit --audit-level=high`, `py -m pip_audit`). Anota cuántos errores hay por regla o paquete y su severidad. No corrijas nada ni instales dependencias o herramientas: si algo no se puede medir (faltan dependencias instaladas, la herramienta no está, los tests necesitan una BD que no está corriendo), dilo y sigue. Si no hay tests, anótalo: el paso de tests de la CI fallaría sin archivos de test.

2. **Pregúntame** todo lo que no puedas confirmar en el código, en una sola tanda. No preguntes lo que ya averiguaste en el paso 1 ni lo que no aplica al proyecto. Como mínimo:
   - Propósito del sistema y usuarios.
   - Términos del negocio para el glosario.
   - Decisiones técnicas importantes que conozca y que no estén escritas.
   - Carpetas o archivos que no debes tocar.
   - Versiones de producción de las bases de datos del proyecto que no hayas encontrado (omítelo si no hay BD).
   - Flujos críticos del sistema (candidatos a tests end-to-end).
   - Repo del marketplace wind-kit, solo si no lo encontraste en el paso 1.

3. **Propón.** Escribe la propuesta completa en `.claude/tickets/0-inicializacion.md`, para que la revise con calma y quede registrada. `.claude/tickets/` queda ignorado por git: nunca la agregues al *staging*. En el chat muéstrame **solo un resumen**:
   - la tabla del estado inicial;
   - las decisiones que necesitas de mí, numeradas y con tu recomendación;
   - los archivos agrupados: copiados sin cambios (solo nombres), adaptados (una línea cada uno con qué cambia) y nuevos del proyecto;
   - la ruta de la propuesta completa.

   La propuesta completa incluye:
   - **Estado inicial y CI en verde**, al principio: una tabla con lo medido en el paso 1 (lint, format, tests, auditoría: ✅ / ❌ con conteos / ⚪ no medido) y, para cada ❌, cómo quedará la CI en verde desde el primer commit:
     - **Lint heredado:** primero lo que el linter corrige solo (`--fix`), en un commit aparte y solo si lo apruebo. Lo que quede no se arregla durante la instalación: se aplica un **trinquete** (las reglas que fallan pasan a advertencia y se fija un tope igual al conteo actual, p. ej. `eslint --max-warnings <N>`; en ruff, `per-file-ignores` con las reglas que fallan solo en los archivos existentes). El tope solo baja.
     - **Dependencias vulnerables:** primero `npm audit fix` (nunca `--force`) o actualizar dentro del rango de versiones declarado; muéstrame qué cambia en el lockfile. Si lo alto o crítico sigue, propón para cada paquete actualizar de versión mayor en un ticket propio o reemplazarlo; bajar `--audit-level` es debilitar la CI y solo lo decido yo.
     - **Tests que fallan:** no los corrijas ni los desactives; lístalos y propón un ticket. Decido yo si la CI arranca en rojo hasta corregirlos.
     - **Sin tests:** propón cómo hacer que el paso pase sin archivos de test (p. ej. `--passWithNoTests` en Vitest) y que se quite con el primer test.
   - Copia de las plantillas de `${CLAUDE_PLUGIN_ROOT}/plantillas/proyecto/` al repo con el script de copia. Lista las que se copian sin cambios y, de las que se adaptan (campos `<completar>` u otros ajustes), muestra solo los cambios respecto de la plantilla.
   - **Archivos del kit** (`.claude/reglas/*.md`, `docs/checklist-revision.md`) y **anexos** que apliquen: se copian sin cambios. Los anexos no se copian solos: nómbralos (`--copiar .claude/reglas/stack/<anexo>.md`). Las excepciones del proyecto van en "Ajustes del proyecto" de `CLAUDE.md`, nunca editando un archivo del kit.
   - `CLAUDE.md`: importa los anexos que aplican. Si es monorepo, crea además `backend/CLAUDE.md` y `frontend/CLAUDE.md` a partir de `${CLAUDE_PLUGIN_ROOT}/plantillas/CLAUDE.backend.md` y `CLAUDE.frontend.md`, cada uno con sus anexos; si es un solo proyecto, los imports van en el `CLAUDE.md` raíz.
   - El contexto inicial en `docs/contexto/` siguiendo las instrucciones de `/wind-kit:actualizar-mapa completo`, con dos diferencias: mapea el código tal como está aunque haya cambios sin commit (todo es nuevo para el kit) y, como último commit mapeado, usa el `HEAD` actual (`git rev-parse --short HEAD`). Si el repo aún no tiene commits, deja `<sin commits>`: el próximo `/wind-kit:actualizar-mapa` hará un mapeo completo.
   - Si el proyecto tiene bases de datos y no existe, `docker-compose.test.yml` a partir de `${CLAUDE_PLUGIN_ROOT}/plantillas/docker-compose.test.yml`, solo con sus servicios y las versiones de producción. Si existe uno equivalente, úsalo y no lo dupliques. Sin BD, no se crea.
   - **CI**: completa la configuración de `.github/workflows/verificar.yml` y borra lo que no aplica: el job `backend` o `frontend` (con sus variables en `env`) y los servicios de BD que el proyecto no usa (con sus `TEST_*_URL`). Para `GITLEAKS_VERSION` y `SEMGREP_VERSION` consulta la última versión publicada (`gh release view --repo gitleaks/gitleaks --json tagName`, `gh release view --repo semgrep/semgrep --json tagName`). Usa la misma versión de gitleaks en el `rev` de `.pre-commit-config.yaml`, para que la CI y el pre-commit revisen igual. Si el repo ya tiene flujos en `.github/workflows/`, léelos, dime qué verifican y propón cómo convivir sin duplicar (p. ej. que el flujo de despliegue llame a `verificar.yml`). No modifiques flujos existentes sin mi aprobación.
   - **Pre-commit**: ajusta `.pre-commit-config.yaml` a las partes del proyecto (quita ruff si no hay Python; activa eslint con la carpeta y extensiones correctas si hay frontend JS/TS).
   - Si hay BD: que los tests lean la conexión de las variables `TEST_*_URL` de los anexos de datos (o mapea los nombres que ya use el proyecto en `verificar.yml`).
   - Si los tests no están preparados para TDD (sin fixtures de BD de prueba, sin configuración de Vitest), propón los cambios mínimos y pregúntame antes de incluirlos; pueden requerir dependencias.
   - Agregar `.claude/tickets/` y `.claude/settings.local.json` al `.gitignore` (crearlo si no existe).
   - **Finales de línea**, solo si no hay `.gitattributes` y el equipo trabaja en Windows o el repo mezcla LF y CRLF: propón un `.gitattributes` con `* text=auto eol=lf` (y `*.bat`, `*.cmd` con `eol=crlf`). En un repo existente, avísame que normalizar los archivos ya commiteados (`git add --renormalize .`) genera un diff grande: va en un commit aparte, y decido yo si se hace.

4. Con mi aprobación, anota en `.claude/tickets/0-inicializacion.md` lo que decidí en cada punto. Luego copia las plantillas con `copiar-plantillas.py --copiar` y luego edita las que se adaptan; no reescribas a mano las que van sin cambios. Para el `.gitignore` usa la herramienta Edit (el hook bloquea escribirlo por Bash porque menciona `settings.local.json`). Deja todo en *staging* y propón el mensaje de commit.

   `.claude/settings.json` y `.claude/wind-kit.json` están protegidos contra el agente: los crea el script de instalación, que ejecuto yo (a ti el hook te lo impide). Si `.claude/settings.json` ya existía, el script no lo toca: muéstrame cómo integrar los permisos del kit para que lo edite yo.

5. Dame **el comando exacto** para terminar la instalación, con la ruta del plugin resuelta y `--repo-kit <dueño/repo>` solo si el repo del kit no es `WindDistinct/wind-kit`:
   ```
   py -3 "${CLAUDE_PLUGIN_ROOT}/scripts/instalar.py" [--repo-kit dueño/repo]
   ```
   Explícame que crea `.claude/settings.json` (copia de la plantilla) y `.claude/wind-kit.json` (versión instalada), e instala y activa pre-commit. Después lístame lo que sigue siendo manual:
   - Probar el bloqueo: pedirle al agente "haz git commit" y confirmar que se bloquea.
   - Revisar los cambios y hacer el commit.
   - En GitHub → Settings → Advanced Security (o "Code security"): activar **Dependabot alerts** y **Dependabot security updates**.
   - Pedir a cada compañero que, al abrir el repo, acepte la confianza de la carpeta, ejecute `claude plugin install wind-kit@wind-kit --scope project` y active pre-commit (`py -m pip install pre-commit` y `py -m pre_commit install`).
   - Acordar con el equipo: no se mergea un PR con la CI en rojo.
