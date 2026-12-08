## Seguridad (no negociable)
- Nunca leer, imprimir ni commitear secretos (`.env`, llaves, tokens). Configuración vía variables de entorno.
- Toda entrada externa se valida; toda consulta a BD es parametrizada.
- Todo endpoint o ruta nueva declara su autenticación y autorización, también a nivel de recurso (el usuario A no accede a datos del usuario B).
- No exponer trazas ni errores internos al cliente.

## CI y revisiones automáticas
- La CI (`.github/workflows/verificar.yml`) y el pre-commit (`.pre-commit-config.yaml`) son controles de seguridad: no los modifiques, desactives ni debilites sin aprobación explícita.
- Nunca silencies un hallazgo (`# nosemgrep`, `# noqa`, `gitleaks:allow`, bajar `--audit-level`, excluir archivos) sin explicar por qué es un falso positivo y obtener aprobación. La excepción queda registrada en el ticket.
- Nunca sugieras saltarte el pre-commit (`--no-verify`, `SKIP=`).
- Si un secreto llegó a un commit, avisa de inmediato: el secreto debe **rotarse** (cambiarse) aunque se borre del código, porque queda en el historial.
- Para entender un fallo de la CI, usa `/wind-kit:ci`.

- Las reglas específicas de backend y frontend están en el `CLAUDE.md` de cada carpeta (monorepo) o al final del `CLAUDE.md` raíz.
