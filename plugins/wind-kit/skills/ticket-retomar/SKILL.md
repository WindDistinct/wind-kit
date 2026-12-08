---
disable-model-invocation: true
description: Retoma el ticket de la rama actual en una sesión nueva
---
1. Obtén la rama actual (`git branch --show-current`) y extrae el número de issue (`<tipo>/<N>-...`). Si $ARGUMENTS trae un número, usa ese. Abre `.claude/tickets/<N>-*.md`; si no existe, avísame y sugiere `/wind-kit:ticket <N>`.
2. Revisa si el issue cambió desde la fecha "Actualizado" del ticket: `gh issue view <N> --json updatedAt,comments,labels,state`. Si hay comentarios nuevos o el issue se cerró, resúmemelos.
3. Revisa `git log main..HEAD --oneline` y `git status` para ver lo commiteado y lo pendiente.
4. Resúmeme en pocas líneas:
   - Estado y último paso completado (según la bitácora).
   - Siguiente paso del plan.
   - Decisiones o pendientes abiertos.
   - Diferencias entre la bitácora y el estado real de git, si las hay.
5. Espera mi indicación antes de continuar.
