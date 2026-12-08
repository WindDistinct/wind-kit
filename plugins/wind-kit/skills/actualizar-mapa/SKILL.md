---
disable-model-invocation: true
description: Actualiza docs/contexto/ (incremental por defecto; "completo" para revisar todo)
---
Modo: $ARGUMENTS (vacío = incremental; `completo` = todo el repositorio)

1. **Determina el alcance:**
   - Incremental: lee el hash de "Último commit mapeado" en `docs/contexto/INDICE.md` y lista los archivos cambiados con `git diff --name-only <hash>..HEAD`. Si no hay hash válido, avísame y pasa a modo completo.
   - Completo: recorre todo el repositorio (excluye `node_modules`, entornos virtuales, builds y archivos generados).
   - En ambos modos, ignora los cambios sin commit y avísame si los hay.

2. **Analiza** solo lo que esté en alcance y determina qué afecta a cada archivo de contexto:
   - `arquitectura.md`: módulos, puntos de entrada, modelos, autenticación, integraciones, zonas frágiles.
   - `glosario.md`: términos nuevos o renombrados (pregúntame su significado de negocio; no lo inventes).
   - `convenciones.md`: patrones nuevos o que cambiaron, con un archivo de ejemplo real.
   - `decisiones/`: si detectas una decisión relevante sin registrar, propón un ADR nuevo (numeración correlativa).

3. **Muéstrame la propuesta** como diff por archivo, con un resumen al inicio. No escribas nada aún.

4. Con mi aprobación: aplica los cambios, actualiza en `INDICE.md` el hash (`git rev-parse --short HEAD`) y la fecha, y verifica que `INDICE.md` no supere ~40 líneas. Deja los cambios en *staging* y propón el mensaje de commit.
