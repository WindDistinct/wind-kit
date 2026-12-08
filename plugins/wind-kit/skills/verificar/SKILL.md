---
disable-model-invocation: true
description: Verificación completa antes del PR: lanza los 5 subagentes en paralelo y consolida un informe
---
Verificación completa de los cambios de esta rama frente a `main` $ARGUMENTS.

1. **Antes de lanzar**, obtén requerimiento, alcance, criterios de aceptación y plan aprobado del ticket de la rama actual (`.claude/tickets/<N>-*.md`). Si no hay ticket o falta algo, pídemelo y espera. Cambia el estado del ticket a `en verificación`.
2. Lanza **en paralelo** los subagentes `wind-kit:revisor`, `wind-kit:probador`, `wind-kit:auditor-seguridad`, `wind-kit:analista-performance` y `wind-kit:verificador-requisitos`, pasando a cada uno el contexto que su descripción indica.
3. Consolida un solo informe:
   - **Veredicto general**: listo para PR / requiere cambios / bloqueado.
   - **Bloqueantes** (🔴 de cualquier subagente), sin duplicados y con el subagente de origen.
   - **A corregir** (🟡/🟠) y **sugerencias** (🔵).
   - Tabla de criterios de aceptación (del verificador) y resultado de tests y cobertura (del probador).
   - Diff de los tests agregados por el probador.
4. No corrijas nada. Propón el orden en que conviene atender los hallazgos y espera mi decisión.

5. Escribe el resumen (veredicto, bloqueantes y criterios) en la sección "Verificación" del ticket. Cuando no queden bloqueantes, cambia el estado a `listo para PR` y sugiere `/wind-kit:redactar pr`.
