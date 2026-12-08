---
disable-model-invocation: true
description: Redacta la descripción del PR o un comentario para el issue (no publica nada)
---
Qué redactar: $ARGUMENTS (`pr` o `comentario`; si viene vacío, pregúntame).

Usa como fuente el ticket de la rama actual (`.claude/tickets/<N>-*.md`), `git log main..HEAD` y el diff.

**`pr`**: sigue `.github/pull_request_template.md`.
- En "Qué cambia y por qué" escribe un borrador breve y márcalo `<!-- BORRADOR: reescríbelo con tus palabras -->`. Esa sección debe terminar escribiéndola la persona.
- Incluye `Closes #<N>`, las decisiones del ticket y el resumen de "Verificación".
- Si no se ejecutó la verificación que corresponde al cambio (`/wind-kit:revisar` y `/wind-kit:probar`, o `/wind-kit:verificar` si el cambio es sensible o grande; ver `CLAUDE.md`) o tiene bloqueantes abiertos, avísame antes de redactar.

**`comentario`**: pregúntame el propósito (avance, pregunta al autor, bloqueo, cierre) y redacta un texto breve y claro para el issue.

Entrégame el texto listo para copiar y, aparte, el comando `gh` para publicarlo. **No lo ejecutes**; solo yo publico en GitHub.
