---
disable-model-invocation: true
description: Empieza a trabajar un issue de GitHub - crea el ticket local, la rama y el plan
---
Issue: #$ARGUMENTS

1. **Valida el punto de partida.** Si no se indicó número de issue, pídemelo. Ejecuta `git status`: si hay cambios sin commit, detente y avísame. Si ya existe `.claude/tickets/$ARGUMENTS-*.md`, no lo sobrescribas: sugiere `/wind-kit:ticket-retomar`.

2. **Lee el issue (solo lectura):**
   `gh issue view $ARGUMENTS --json number,title,body,labels,comments,assignees,milestone,url`
   Lee también los issues o PRs que mencione, si son relevantes.

3. **Define tipo y rama.**
   - Tipo según etiquetas: `bug` → `fix`; `enhancement`/`feature` → `feat`; `documentation` → `docs`; `refactor` → `refactor`. Si no es claro, pregúntame.
   - Rama: `<tipo>/<N>-<descripcion>` (descripción en minúsculas, sin tildes, palabras separadas por guiones, máximo 5 palabras). Ej.: `feat/123-login-con-google`.

4. **Crea el ticket** en `.claude/tickets/<N>-<descripcion>.md` a partir de `${CLAUDE_PLUGIN_ROOT}/plantillas/ticket.md`. Llena Requerimiento, Alcance y Criterios de aceptación **solo con lo que dice el issue**.

5. **Pregúntame** en una sola tanda todo lo ambiguo o faltante: alcance, criterios no verificables, casos borde, restricciones. Registra preguntas y respuestas en el ticket y ajusta alcance y criterios. Pide mi confirmación de los criterios finales.

6. **Crea la rama** desde `main` actualizado (`git switch main`, luego `git switch -c <rama>`). Si `main` local podría estar desactualizado, avísame para que haga `git pull` yo.

7. **Planifica** siguiendo `/wind-kit:plan`. Tras mi aprobación, escribe el plan en "Plan aprobado" y cambia el estado a `en curso`.
