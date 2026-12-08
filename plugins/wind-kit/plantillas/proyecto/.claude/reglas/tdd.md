## TDD y tests
**Ciclo obligatorio por cada criterio de aceptación o bug:**
1. **Rojo:** escribe el test. Ejecútalo y **muéstrame la salida del fallo**. Debe fallar por la razón correcta (una aserción que no se cumple), no por un error de import, sintaxis o configuración.
2. **Verde:** escribe el código mínimo para que pase. Ejecuta la suite completa del área afectada.
3. **Refactorizar:** limpia el código con los tests en verde. Si cambia el comportamiento, vuelve al paso 1.

**Código existente (tests de caracterización):** un test sobre código que ya funciona nace en verde, así que no prueba nada por sí solo. Demuestra que detecta el fallo: rompe temporalmente el código que cubre (p. ej. invierte una condición), ejecuta el test y **muéstrame la salida en rojo**; luego revierte el cambio a mano y muestra que vuelve a verde. El código de producción debe quedar idéntico al de antes.

**Niveles** (las herramientas de cada uno están en los anexos del stack, `.claude/reglas/stack/`):
| Nivel | Obligatorio | Qué prueba |
|---|---|---|
| Unitario | Sí | Reglas de negocio |
| Integración | Sí, si hay backend | Endpoint + servicios reales: validación, permisos, consultas |
| Componentes | Sí, si hay frontend | Lo que el usuario ve y hace en un componente |
| End-to-end | Solo flujos críticos, si el proyecto lo tiene configurado | Recorrido completo en el navegador |

**Reglas:**
- Cada criterio de aceptación tiene al menos un test, y el ticket indica cuál (`CA1 → tests/pedidos/test_router.py::test_filtra_por_rango`).
- Corregir un bug empieza con un test que lo reproduce.
- El nombre del test describe el comportamiento: `test_usuario_sin_permiso_recibe_403`, no `test_pedidos_2`. El idioma de los nombres de código y tests lo define `docs/contexto/convenciones.md`; los ejemplos del kit son ilustrativos.
- Un test, un comportamiento. Organízalo en preparar → actuar → verificar.
- Si el proyecto tiene bases de datos, los tests de integración usan las reales de `docker-compose.test.yml` (mismas versiones que producción, puertos distintos a los de desarrollo; las variables de conexión están en cada anexo de datos). Si no están corriendo, avísame; nunca apuntes los tests a bases de datos de desarrollo o producción.
  Levantar: `docker compose -f docker-compose.test.yml up -d` · Bajar: `docker compose -f docker-compose.test.yml down -v`
- Solo se simulan (mock) servicios externos de terceros (pagos, correo, APIs ajenas), nunca nuestro propio código ni nuestras bases de datos.
- La cobertura se reporta como dato orientativo, sin umbral. La medida real es que cada criterio tenga un test que se vio fallar.
- No borres ni debilites un test existente para que pase; si crees que el test está mal, explícame por qué y espera mi decisión.
