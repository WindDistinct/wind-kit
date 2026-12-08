# Frontend React

> Anexo del kit para proyectos con frontend React. No lo edites: los ajustes del proyecto van en `CLAUDE.md` ("Ajustes del proyecto").
> La arquitectura de referencia aplica a proyectos y funcionalidades nuevas; en proyectos existentes con otra estructura manda la actual (`docs/contexto/convenciones.md`).

## Reglas
- No usar `dangerouslySetInnerHTML` ni `eval`.
- No guardar tokens en `localStorage` sin discutirlo antes.
- Validar formularios en el cliente, sin confiar en eso para la seguridad (el backend valida siempre).
- Datos de la API mediante TanStack Query en proyectos nuevos (o el mecanismo existente); los componentes no llaman a `fetch` directamente.
- Justificar cada `useEffect` y sus dependencias.

## Tests
| Nivel | Herramienta |
|---|---|
| Componentes (lo que el usuario ve y hace) | Vitest + Testing Library |
| End-to-end (solo flujos críticos, si el proyecto lo tiene) | Playwright |

- Se prueba lo que el usuario ve y hace (textos, botones, roles), no detalles internos (estado, nombres de funciones).
- La API se simula en el borde (`api.js` o el cliente HTTP), no dentro de los componentes.

## Checklist de revisión
- [ ] Seguridad: sin `dangerouslySetInnerHTML`; tokens fuera de `localStorage` salvo decisión registrada.
- [ ] Performance: sin peticiones duplicadas ni re-renders evidentes innecesarios.

## Arquitectura de referencia

### Estructura: por funcionalidad
```
src/
  app/                 rutas, providers (QueryClient), layout
  features/
    pedidos/
      components/      componentes de esta funcionalidad
      hooks/           usePedidos, useCrearPedido (TanStack Query)
      api.js           funciones que llaman a la API
      pedidos.test.jsx tests de componentes
  shared/
    components/        UI reutilizable entre features
    lib/               cliente HTTP, utilidades
e2e/                   Playwright (solo flujos críticos)
```
- Una feature no importa archivos internos de otra; lo compartido se mueve a `shared/`.

### Datos de la API: TanStack Query
- Toda lectura con `useQuery` y toda escritura con `useMutation`, dentro de un hook de la feature.
- Después de una escritura, se invalidan las consultas afectadas (`invalidateQueries`).
- Los componentes no llaman a `fetch` ni a `api.js` directamente.
```jsx
export function usePedidos(filtros) {
  return useQuery({ queryKey: ["pedidos", filtros], queryFn: () => api.obtenerPedidos(filtros) });
}
```
