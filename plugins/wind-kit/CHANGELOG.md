# Cambios de wind-kit

Formato: [versionado semántico](https://semver.org/lang/es/).
- **MAJOR** (2.0.0): cambios que obligan a adaptar los proyectos (reglas que se contradicen con las anteriores, comandos renombrados o eliminados).
- **MINOR** (1.1.0): funcionalidades nuevas compatibles (comandos, subagentes, reglas nuevas).
- **PATCH** (1.0.1): correcciones.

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
