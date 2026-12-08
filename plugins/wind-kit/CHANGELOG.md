# Cambios de wind-kit

Formato: [versionado semántico](https://semver.org/lang/es/).
- **MAJOR** (2.0.0): cambios que obligan a adaptar los proyectos (reglas que se contradicen con las anteriores, comandos renombrados o eliminados).
- **MINOR** (1.1.0): funcionalidades nuevas compatibles (comandos, subagentes, reglas nuevas).
- **PATCH** (1.0.1): correcciones.

## [2.4.0] - 2026-12-08
Simplificación tras revisar el kit en busca de sobreingeniería.

### Cambiado
- `CLAUDE.md`: **camino corto para cambios triviales**. Un cambio sin efecto en comportamiento ni interfaz (error de tipeo, texto, comentario, formato, renombrar algo local) se describe en una frase y se aplica con el OK de la persona, sin ticket ni plan. Si cambia comportamiento, aunque sea una línea, aplica TDD.
- `CLAUDE.md`, plantilla de PR y `/wind-kit:redactar`: **verificación proporcional**. `/wind-kit:revisar` y `/wind-kit:probar` siempre; `/wind-kit:verificar` completo solo si el cambio toca autenticación, permisos, entradas externas, dependencias, esquema de datos o consultas, o supera ~200 líneas.
- `git-github.md` y `/wind-kit:mensaje-commit`: los commits de un ticket terminan con `Refs #<N>`; `Closes #<N>` va en la descripción del PR.

### Eliminado
- `scripts/vigilar-protegidos.py` (agregado en 2.3.0). Duplicaba el tiempo de hook de cada comando Bash (~280 ms más) para cubrir una amenaza poco probable en este flujo, y tenía huecos que un hook no puede cerrar (procesos en segundo plano, modificar el propio vigilante). Si un comando modifica un archivo protegido por un camino que `proteger-repo.py` no ve, la defensa vuelve a ser la revisión humana antes del commit.
- Excepción del hook para agregar líneas a `.gitignore` por Bash: `/wind-kit:inicializar` edita el `.gitignore` con la herramienta Edit, que no pasa por el hook.

### Se mantiene
- `git merge-base` permitido (de 2.3.0).

## [2.3.0] - 2026-12-08

### Agregado
- `scripts/vigilar-protegidos.py` (hook antes y después de cada Bash): si un comando modifica un archivo protegido, lo restaura y avisa al agente. Cubre los cambios que `proteger-repo.py` no ve porque no están en el texto del comando, por ejemplo un script escrito por el agente.
  - Vigila `.claude/settings.json`, `.claude/settings.local.json`, `.claude/wind-kit.json`, `~/.claude/settings.json`, `hooks.json` y los scripts del plugin.
  - En los `settings*.json` acepta solo agregar reglas a `permissions.allow`, que es lo que escribe Claude Code cuando la persona acepta un permiso con "no volver a preguntar".
  - Límites: no cubre procesos que el comando deja en segundo plano ni la modificación del propio vigilante. La barrera completa es un sandbox del sistema operativo.

### Corregido
- Hook: `git merge-base` ya no se bloquea (la regla de `git merge` lo atrapaba).

## [2.2.0] - 2026-12-08
Cierra el issue #1.

### Cambiado
- `/wind-kit:inicializar` escribe la propuesta completa en `.claude/tickets/0-inicializacion.md` (ignorado por git), que queda como registro de lo decidido. En el chat muestra solo un resumen: estado inicial, decisiones numeradas con recomendación y archivos agrupados (issue #1, punto 5).
- `/wind-kit:inicializar` (issue #1, punto 7):
  - Ya no pregunta lo que dedujo ni lo que no aplica. El repo del marketplace lo lee de `known_marketplaces.json`, y Docker y las versiones de BD solo se piden si hay BD.
  - Detecta los finales de línea y, en Windows o si el repo mezcla LF y CRLF, propone un `.gitattributes`. Normalizar lo ya commiteado va en un commit aparte y lo decide la persona.
  - Aclara cómo usar `actualizar-mapa` durante la instalación: mapea aunque haya cambios sin commit y usa `HEAD` como último commit mapeado.

### Corregido
- Hook y `settings.json`: `git stash list` y `git stash show` ya no se bloquean, porque solo leen. El resto de `git stash` sigue reservado a la persona.

## [2.1.0] - 2026-12-08

### Agregado
- `/wind-kit:inicializar` mide el estado actual antes de proponer (issue #1, punto 3): ejecuta lint, format, tests y auditoría de dependencias sobre el código existente, y la propuesta empieza con esa tabla y con cómo quedará la CI en verde desde el primer commit.
- Estrategia estándar para lo heredado: `--fix` en un commit aparte; **trinquete** para el lint restante (tope de advertencias o reglas ignoradas solo en archivos existentes); `npm audit fix` sin `--force` y actualizaciones dentro del rango declarado; tests que fallan van a un ticket.
- `seguridad.md`: regla del trinquete (el tope de la deuda heredada solo baja).
- `tdd.md`: tests de caracterización sobre código existente. Como nacen en verde, se demuestra que detectan el fallo rompiendo temporalmente el código y mostrando el rojo (issue #1, punto 4.1).

### Cambiado
- `tdd.md`: el idioma de los nombres de código y tests lo define `docs/contexto/convenciones.md`; los ejemplos del kit son ilustrativos (punto 4.2).
- `checklist-revision.md`: acepta los tests de caracterización como "test que se vio fallar".
- La versión de gitleaks del pre-commit ya no viene fijada (`v8.23.0`): `/wind-kit:inicializar` usa la misma que `GITLEAKS_VERSION` de la CI, y ambos archivos lo indican en un comentario (punto 4.3).

## [2.0.0] - 2026-12-08
Reglas del kit sin stack y anexos por tecnología (issue #1, punto 2). **MAJOR:** mueve y elimina archivos de reglas; `/wind-kit:actualizar-kit` guía la migración.

### Cambiado
- Archivos **del kit** (`.claude/reglas/*.md`, `docs/checklist-revision.md`): ya no mencionan ninguna tecnología, se copian sin cambios y no se editan en el proyecto. Las excepciones van en la nueva sección "Ajustes del proyecto" de `CLAUDE.md`.
- `tdd.md`: niveles genéricos (unitario, integración, componentes, end-to-end); las herramientas están en los anexos.
- `migraciones.md`: solo lo general (clasificación, *expand → migrate → contract*, nunca modificar migraciones aplicadas); lo de cada BD pasó a su anexo.
- `checklist-revision.md`: ítems genéricos; los de cada tecnología pasaron a su anexo.
- `CLAUDE.backend.md` y `CLAUDE.frontend.md`: solo comandos y los imports de los anexos.
- CI (`verificar.yml`): sin el job `config` ni los `if`; `/wind-kit:inicializar` borra los jobs y servicios de BD que no aplican.
- Subagentes `auditor-seguridad`, `analista-performance` y `probador`: sin suponer FastAPI + React; leen los anexos presentes.
- `/wind-kit:actualizar-kit` distingue archivos del kit (se reemplazan) de archivos del proyecto (se integran).

### Agregado
- Anexos en `.claude/reglas/stack/`: `backend-fastapi`, `frontend-react`, `datos-postgresql`, `datos-mongodb`, `datos-redis`. `/wind-kit:inicializar` copia solo los que aplican.

### Eliminado
- `.claude/reglas/arquitectura.md`: su contenido está en la sección "Arquitectura de referencia" de `backend-fastapi.md` y `frontend-react.md`, y lo de Redis/MongoDB en sus anexos de datos.

## [1.1.0] - 2026-12-08

### Corregido
- El hook ya no bloquea el flujo de `/wind-kit:inicializar` (issue #1):
  - Permite ejecutar los scripts del propio plugin, verificando que la ruta sea la del plugin instalado.
  - Permite agregar líneas a `.gitignore` aunque mencionen `.claude/settings.local.json`.
  - Permite leer los archivos protegidos y los del plugin con un solo comando de lectura (`cat`, `ls`, `head`, `tail`, `grep`, `find`, `wc`, `diff`), sin redirecciones, tuberías ni encadenados.

### Agregado
- `scripts/copiar-plantillas.py`: copia las plantillas de proyecto sin que el agente las reescriba. Nunca sobrescribe archivos existentes ni crea los protegidos.
- `/wind-kit:inicializar` usa el script para copiar y lee los archivos del plugin con Read.
- `scripts/instalar.py` (issue #1, punto 6): lo ejecuta la persona al final de `/wind-kit:inicializar`. Crea `.claude/settings.json` y `.claude/wind-kit.json` e instala y activa pre-commit en un solo paso, sin sobrescribir lo que exista. El hook impide que lo ejecute el agente.

### Cambiado
- Ya no se pide ejecutar `pre_commit autoupdate` al instalar ni a cada compañero: las versiones de `.pre-commit-config.yaml` se actualizan por PR.

## [1.0.0] - 2026-12-07
Primera versión.

### Comandos
`inicializar`, `actualizar-kit`, `actualizar-mapa`, `ticket`, `ticket-retomar`, `ticket-cerrar`, `plan`, `explicar`, `mensaje-commit`, `revisar`, `probar`, `auditar-seguridad`, `analizar-performance`, `verificar-requisitos`, `verificar`, `redactar`, `ci`, `aprender`.

### Subagentes
`revisor`, `probador`, `auditor-seguridad`, `analista-performance`, `verificador-requisitos`.

### Protección (hook)
- git: sin commit, push ni operaciones que descarten o reescriban trabajo.
- GitHub (`gh`): solo lectura.
- Kit: el agente no puede modificar permisos, la configuración ni el plugin.

### Plantillas de proyecto
- `CLAUDE.md` y reglas: principios (10, con orden de prioridad), TDD, arquitectura de referencia FastAPI + React, migraciones, seguridad, git/GitHub, tickets.
- Contexto del proyecto (`docs/contexto/`), checklist de revisión, plantilla de PR.
- CI (`verificar.yml`): lint, tests con PostgreSQL/Redis/MongoDB, pip-audit, npm audit, gitleaks, Semgrep. Reutilizable desde flujos de despliegue.
- Pre-commit: gitleaks, detección de llaves privadas, ruff.
