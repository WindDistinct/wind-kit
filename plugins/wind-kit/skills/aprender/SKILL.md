---
disable-model-invocation: true
description: Explica un concepto usando el código de este repo como ejemplo, y termina con preguntas
---
Tema: $ARGUMENTS (si viene vacío, pregúntame qué quiero aprender; también puedes sugerirme temas a partir del último cambio o ticket).

No modifiques ningún archivo. Soy desarrollador, pero este tema puede ser nuevo para mí.

1. **Qué es y para qué sirve**, en 3-5 líneas y sin jerga innecesaria. Si usas un término técnico, defínelo.
2. **Dónde aparece en este repo**: busca 1-2 ejemplos reales (archivo:línea) y recórrelos paso a paso. Si el tema no aparece en el repo, dilo y usa un ejemplo mínimo con el stack del proyecto (ver `CLAUDE.md`).
3. **Por qué se hace así aquí**: relaciónalo con `.claude/reglas/` (principios, arquitectura, TDD) o con los ADR, si aplica.
4. **Errores comunes** con este tema y cómo detectarlos al revisar código del agente.
5. **Para profundizar**: la sección de la documentación oficial que conviene leer (nombre de la página, no inventes URLs).
6. **Comprueba**: hazme 3 preguntas de comprensión aplicadas a este repo. Espera mis respuestas antes de corregirlas, y corrígelas explicando el porqué.
