# Cambios de wind-kit

Formato: [versionado semántico](https://semver.org/lang/es/).
- **MAJOR** (2.0.0): cambios que obligan a adaptar los proyectos (reglas que se contradicen con las anteriores, comandos renombrados o eliminados).
- **MINOR** (1.1.0): funcionalidades nuevas compatibles (comandos, subagentes, reglas nuevas).
- **PATCH** (1.0.1): correcciones.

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
