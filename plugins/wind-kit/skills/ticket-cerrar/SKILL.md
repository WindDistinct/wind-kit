---
disable-model-invocation: true
description: Cierra el ticket de la rama actual después del merge y registra lo aprendido
---
1. Identifica el ticket de la rama actual (o el número en $ARGUMENTS) y abre `.claude/tickets/<N>-*.md`.
2. Verifica en GitHub (solo lectura) que el PR esté mergeado: `gh pr list --head <rama> --state merged --json number,title,mergedAt,url`. Si no lo está, detente y avísame.
3. Completa el ticket:
   - Estado `cerrado`, fecha y enlace al PR.
   - **Lecciones**: qué salió bien, qué costó, qué preguntas debieron hacerse antes y qué corrección tuve que repetirte.
4. Propón (no apliques sin mi aprobación):
   - Reglas nuevas para `CLAUDE.md` o `.claude/reglas/` a partir de las correcciones que se repitieron.
   - ADR para decisiones relevantes que no se registraron.
   - Si el cambio afectó módulos, flujos o términos del dominio: ejecutar `/wind-kit:actualizar-mapa`.
   - Issues nuevos a partir de "Fuera de alcance detectado" (redacta el texto; los creo yo).
5. Indícame los pasos que me tocan a mí: `git switch main`, `git pull` y borrar la rama local (`git branch -d <rama>`).
