---
disable-model-invocation: true
description: Verifica que lo construido cumple el requerimiento y el plan (subagente verificador-requisitos)
---
Usa el subagente `wind-kit:verificador-requisitos` sobre los cambios de esta rama $ARGUMENTS.

Pásale en el prompt, textualmente, las secciones Requerimiento, Alcance, Criterios de aceptación y Plan aprobado del ticket de la rama actual (`.claude/tickets/<N>-*.md`). Si no hay ticket o alguna sección está vacía, pídemela antes de lanzarlo; no la reconstruyas de memoria.

Muéstrame su informe completo.
