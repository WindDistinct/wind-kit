---
disable-model-invocation: true
description: Propone un mensaje de commit para los cambios en staging (no hace commit)
---
Revisa `git diff --staged` $ARGUMENTS y propón un mensaje de commit:

- Formato Conventional Commits: `tipo(alcance): resumen` (máx. 72 caracteres), línea en blanco, cuerpo breve con el *por qué*.
- Si el staging mezcla cambios no relacionados, sugiere dividirlo y en qué grupos.
- Si no hay nada en staging, avísame.

Entrégame el comando listo para copiar (`git commit -m "..." -m "..."`). **No lo ejecutes.**
