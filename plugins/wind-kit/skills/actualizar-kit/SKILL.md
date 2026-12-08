---
disable-model-invocation: true
description: Lleva a este repo los cambios de una versión nueva de wind-kit (reglas, CLAUDE.md, CI, plantillas)
---
Los comandos, subagentes y el hook se actualizan solos con el plugin. Pero las reglas, `CLAUDE.md`, la CI y demás archivos del proyecto se copiaron desde plantillas y **no** se actualizan solos. Este comando los sincroniza. **No escribas nada hasta que yo apruebe.**

1. **Versiones:** lee la versión instalada en el repo (`.claude/wind-kit.json`) y la del plugin (`${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`). Si son iguales, dímelo y termina. Si el repo no tiene `.claude/wind-kit.json`, sugiere `/wind-kit:inicializar`.

2. **Novedades:** resume lo que cambió entre ambas versiones. Si existe `${CLAUDE_PLUGIN_ROOT}/CHANGELOG.md`, úsalo; si no, compara las plantillas.

3. **Compara** cada archivo de `${CLAUDE_PLUGIN_ROOT}/plantillas/proyecto/` con su equivalente en el repo (lee el plugin con Read). Hay dos clases de archivos:
   - **Del kit** — `.claude/reglas/*.md`, los anexos de `.claude/reglas/stack/` y `docs/checklist-revision.md`. No se editan en el proyecto: propón reemplazarlos por la versión del plugin. Si un archivo del kit tiene cambios locales, muéstramelos y propón moverlos a "Ajustes del proyecto" en `CLAUDE.md` antes de reemplazarlo. Los anexos se actualizan solo si ya están en el repo; si el plugin trae un anexo nuevo que corresponde al stack del proyecto, propón agregarlo (y su import en el `CLAUDE.md` que corresponda).
   - **Del proyecto** — todo lo demás (`CLAUDE.md`, CI, pre-commit, plantilla de PR, `docker-compose.test.yml`). Se adaptaron al instalar: compara con la plantilla y clasifica cada diferencia como **cambio del kit** (propón aplicarlo) o **personalización del proyecto** (consérvala y avísame si choca con el cambio del kit).
   - **Archivo nuevo** del kit: propón crearlo. **Archivo eliminado** del kit: propón borrarlo y dime dónde quedó su contenido (el CHANGELOG lo indica).
   Nunca toques `docs/contexto/` ni `.claude/tickets/`: son del proyecto.

4. **Muéstrame la propuesta** como diff por archivo, con lo que se aplica, lo que se conserva y los conflictos.

5. Con mi aprobación, aplica los cambios. `.claude/settings.json` y `.claude/wind-kit.json` están protegidos: muéstrame su contenido final para que los actualice yo (incluida la nueva versión en `wind-kit.json`). Deja el resto en *staging* y propón el mensaje de commit.
