## TDD y tests
**Ciclo obligatorio por cada criterio de aceptación o bug:**
1. **Rojo:** escribe el test. Ejecútalo y **muéstrame la salida del fallo**. Debe fallar por la razón correcta (una aserción que no se cumple), no por un error de import, sintaxis o configuración.
2. **Verde:** escribe el código mínimo para que pase. Ejecuta la suite completa del área afectada.
3. **Refactorizar:** limpia el código con los tests en verde. Si cambia el comportamiento, vuelve al paso 1.

**Niveles:**
| Nivel | Obligatorio | Qué prueba | Herramienta |
|---|---|---|---|
| Unitario backend | Sí | Reglas de negocio de los servicios | pytest |
| Integración API | Sí | Endpoint + servicios reales: validación, permisos, consultas | pytest + `TestClient`/`httpx` |
| Componentes React | Sí | Lo que el usuario ve y hace en un componente | Vitest + Testing Library |
| End-to-end | Solo flujos críticos, si el proyecto tiene Playwright | Recorrido completo en el navegador | Playwright |

**Reglas:**
- Cada criterio de aceptación tiene al menos un test, y el ticket indica cuál (`CA1 → tests/pedidos/test_router.py::test_filtra_por_rango`).
- Corregir un bug empieza con un test que lo reproduce.
- El nombre del test describe el comportamiento: `test_usuario_sin_permiso_recibe_403`, no `test_pedidos_2`.
- Un test, un comportamiento. Organízalo en preparar → actuar → verificar.
- Los tests de integración usan PostgreSQL, Redis y MongoDB reales levantados con `docker-compose.test.yml`. Si no están corriendo, avísame; nunca apuntes los tests a bases de datos de desarrollo o producción.
- Solo se simulan (mock) servicios externos de terceros (pagos, correo, APIs ajenas), nunca nuestro propio código ni nuestras bases de datos.
- La cobertura se reporta como dato orientativo, sin umbral. La medida real es que cada criterio tenga un test que se vio fallar.
- No borres ni debilites un test existente para que pase; si crees que el test está mal, explícame por qué y espera mi decisión.
