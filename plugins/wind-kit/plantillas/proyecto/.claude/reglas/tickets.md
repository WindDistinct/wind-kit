## Tickets
- Cada tarea nace de un issue de GitHub (`/wind-kit:ticket <N>`) y tiene un archivo local en `.claude/tickets/<N>-<descripcion>.md` (personal, ignorado por git). La rama `<tipo>/<N>-<descripcion>` indica cuál es el ticket activo.
- El ticket es la fuente de verdad de alcance, criterios y plan. Si algo cambia, actualízalo antes de seguir.
- **Bitácora automática:** al cerrar cada paso del plan, agrega una entrada en "Bitácora" (hecho, decisiones, pendientes, commit sugerido) y actualiza la fecha y el estado.
- Lo que detectes fuera de alcance va a "Fuera de alcance detectado"; no lo implementes.
- Estados: `planificando` → `en curso` → `en verificación` → `listo para PR` → `cerrado` (con `/wind-kit:ticket-cerrar`, tras el merge).
