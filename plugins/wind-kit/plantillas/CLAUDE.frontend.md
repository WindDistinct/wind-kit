# Reglas frontend (React)

- Tests: `<completar>` · Lint: `<completar>`
- Estructura y patrones: `.claude/reglas/arquitectura.md` (proyectos nuevos) o `docs/contexto/convenciones.md` (existentes).
- No usar `dangerouslySetInnerHTML` ni `eval`.
- No guardar tokens en `localStorage` sin discutirlo antes.
- Validar formularios en el cliente, sin confiar en eso para la seguridad (el backend valida siempre).
- Datos de la API mediante TanStack Query en proyectos nuevos (o el mecanismo existente); los componentes no llaman a `fetch` directamente.
- Justificar cada `useEffect` y sus dependencias.
