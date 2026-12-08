# wind-kit

Plugin de Claude Code para trabajar con IA de forma ordenada en proyectos FastAPI + React: planificación antes de código, tickets desde issues de GitHub, TDD, subagentes de verificación, protección de git/GitHub y CI de seguridad.

- **Cómo se usa:** [`MANUAL.md`](MANUAL.md)
- **Qué cambió en cada versión:** [`plugins/wind-kit/CHANGELOG.md`](plugins/wind-kit/CHANGELOG.md)

Este repo es a la vez el **marketplace** (`.claude-plugin/marketplace.json`) y el **plugin** (`plugins/wind-kit/`).

## Instalar
```
gh auth login
gh auth setup-git
claude plugin marketplace add WindDistinct/wind-kit
claude plugin install wind-kit@wind-kit
```
Luego, en cada proyecto: `/wind-kit:inicializar`. Detalles en el manual.

## Publicar una versión nueva
1. Haz los cambios en una rama y prueba el plugin localmente sin instalarlo:
   ```
   claude --plugin-dir ./plugins/wind-kit
   ```
2. Valida el plugin y prueba el hook:
   ```
   claude plugin validate .
   claude plugin validate ./plugins/wind-kit
   py tests/test_proteger_repo.py
   py tests/test_vigilar_protegidos.py
   py tests/test_copiar_plantillas.py
   py tests/test_instalar.py
   py tests/test_plantillas.py
   ```
3. Sube `version` en `plugins/wind-kit/.claude-plugin/plugin.json` según `CHANGELOG.md` (MAJOR.MINOR.PATCH) y registra los cambios en el `CHANGELOG.md`.
   **Sin cambiar `version`, los usuarios no reciben la actualización.**
4. Merge a `main` y crea una etiqueta: `git tag v1.1.0 && git push --tags`.
5. Cada usuario recibe la versión con la actualización automática (si la activó en `/plugin` → Marketplaces) o con `/plugin marketplace update wind-kit`. En cada proyecto, `/wind-kit:actualizar-kit` sincroniza reglas, `CLAUDE.md` y CI.

## Reglas para cambiar el kit
- Los cambios al kit pasan por PR, como cualquier código: el kit es un control de seguridad.
- No cambies el `name` del plugin ni del marketplace: rompe las instalaciones existentes.
- El hook (`plugins/wind-kit/scripts/proteger-repo.py`) se prueba antes de publicar: `py tests/test_proteger_repo.py`. Si cambias el hook, agrega casos a la prueba. Lo mismo con `copiar-plantillas.py` (`py tests/test_copiar_plantillas.py`): el hook le permite escribir, así que sus garantías también son un control de seguridad.
