# Cambios de esquema y migraciones

> Léelo **antes de planificar** cualquier cambio en modelos, tablas, colecciones o formato de datos persistidos, junto con la sección "Migraciones" del anexo de cada base de datos afectada (`.claude/reglas/stack/datos-*.md`).
> Las migraciones son de los cambios más riesgosos: un error puede perder datos en producción sin que ningún test lo detecte.

## En el plan
- Todo cambio de esquema se declara explícitamente en el plan, con un paso propio.
- Clasifícalo como **seguro** (agregar tabla o colección, agregar campo opcional o con valor por defecto, agregar índice) o **destructivo/riesgoso** (borrar o renombrar tabla, colección o campo, cambiar tipo, volver obligatorio un campo sin valor por defecto, borrar índices usados, cambiar claves únicas).
- Los cambios **destructivos o riesgosos** requieren mi aprobación explícita y una estrategia en fases (*expand → migrate → contract*):
  1. Agregar lo nuevo sin quitar lo viejo.
  2. Migrar los datos y desplegar código que use lo nuevo.
  3. En otro ticket, quitar lo viejo cuando nada lo use.

## Siempre
- **Nunca modifiques una migración ya aplicada** (mergeada en `main` o desplegada). Los cambios van en una migración nueva.
- Toda migración se prueba contra la BD de tests antes de proponerla.
- Ninguna migración ni script se ejecuta contra bases de datos de desarrollo compartidas, staging o producción. Eso lo hace la persona.
