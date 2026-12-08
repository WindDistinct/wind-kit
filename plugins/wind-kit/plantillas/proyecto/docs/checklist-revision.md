# Checklist de revisión

Usar en cada PR (lo aplica `/wind-kit:revisar` y también el revisor humano). Cada anexo del stack (`.claude/reglas/stack/`) agrega los ítems de su tecnología en su sección "Checklist de revisión".

## 1. Comprensión (lo revisa una persona)
- [ ] Puedo explicar qué hace el cambio y por qué, sin mirar la explicación del agente.
- [ ] El cambio se limita al alcance acordado en el plan.
- [ ] El diff es lo bastante pequeño para revisarlo en < 30 min.

## 2. Corrección
- [ ] Cumple los criterios de aceptación del requerimiento.
- [ ] Cada criterio de aceptación tiene un test, y ese test se vio fallar antes de implementar (TDD) o, si cubre código existente, rompiendo temporalmente ese código.
- [ ] Hay tests para el camino feliz, errores y casos borde (vacío, nulo, límites).
- [ ] Los tests pasan y fallarían si se rompiera la lógica (no son triviales).
- [ ] No se borró ni debilitó ningún test existente sin justificación aprobada.
- [ ] Solo se simulan servicios de terceros; si hay BD, la de los tests es la de `docker-compose.test.yml`.
- [ ] Manejo de errores explícito; sin excepciones tragadas ni `catch` vacíos.

## 3. Seguridad
- [ ] Sin secretos en código, logs ni commits.
- [ ] Toda entrada externa validada en el borde (servidor) y saneada en formularios (cliente).
- [ ] Endpoints o rutas nuevas con autenticación **y** autorización (¿puede el usuario A ver datos del usuario B?).
- [ ] Errores al cliente sin trazas ni detalles internos.
- [ ] CORS, cookies (`HttpOnly`, `Secure`, `SameSite`) y headers revisados si se tocaron.
- [ ] Sin `eval` ni HTML insertado sin sanear.
- [ ] Dependencias nuevas justificadas y sin vulnerabilidades conocidas (auditoría de dependencias de la CI).
- [ ] La CI está en verde y ningún hallazgo se silenció sin justificación aprobada.

## 4. Datos y migraciones (si el PR cambia el esquema)
- [ ] Cada migración se revisó línea por línea y tiene ida y vuelta, probadas contra la BD de tests.
- [ ] No modifica migraciones ya aplicadas.
- [ ] Los cambios destructivos se aprobaron explícitamente y siguen la estrategia por fases.

## 5. Performance
- [ ] Sin consultas N+1 (consultas o peticiones dentro de bucles).
- [ ] Listados paginados; consultas filtradas usan índices.

## 6. Mantenibilidad
- [ ] Sigue las convenciones del repo.
- [ ] Reutiliza lo existente; no duplica funciones, componentes ni validaciones.
- [ ] Es la solución con menos código que cumple seguridad, corrección y claridad.
- [ ] Se evaluó el impacto sobre el código que ya usaba lo modificado; la suite completa pasa.
- [ ] Sin código muerto ni dependencias sin uso.
- [ ] Ningún error silenciado.
- [ ] Nombres claros; la documentación/README se actualizó si cambió el comportamiento.
