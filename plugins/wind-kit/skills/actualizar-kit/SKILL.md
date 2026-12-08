---
disable-model-invocation: true
description: Lleva a este repo los cambios de una versión nueva de wind-kit (reglas, CLAUDE.md, CI, plantillas)
---
Los comandos, subagentes y el hook se actualizan solos con el plugin. Pero las reglas, `CLAUDE.md`, la CI y demás archivos del proyecto se copiaron desde plantillas y **no** se actualizan solos. Este comando los sincroniza. **No escribas nada hasta que yo apruebe.**

1. **Versiones:** lee la versión instalada en el repo (`.claude/wind-kit.json`) y la del plugin (`${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`). Si son iguales, dímelo y termina. Si el repo no tiene `.claude/wind-kit.json`, sugiere `/wind-kit:inicializar`.

2. **Novedades:** resume lo que cambió entre ambas versiones. Si existe `${CLAUDE_PLUGIN_ROOT}/CHANGELOG.md`, úsalo; si no, compara las plantillas.

3. **Compara** cada archivo de `${CLAUDE_PLUGIN_ROOT}/plantillas/proyecto/` con su equivalente en el repo y clasifica cada diferencia:
   - **Cambio del kit** (la plantilla cambió): propón aplicarlo.
   - **Personalización del proyecto** (el repo difiere de la plantilla por decisión propia: campos completados, reglas ajustadas, excepciones): **consérvala** y avísame si choca con el cambio del kit.
   - **Archivo nuevo** del kit: propón crearlo.
   Nunca toques `docs/contexto/` ni `.claude/tickets/`: son del proyecto.

4. **Muéstrame la propuesta** como diff por archivo, con lo que se aplica, lo que se conserva y los conflictos.

5. Con mi aprobación, aplica los cambios. `.claude/settings.json` y `.claude/wind-kit.json` están protegidos: muéstrame su contenido final para que los actualice yo (incluida la nueva versión en `wind-kit.json`). Deja el resto en *staging* y propón el mensaje de commit.
