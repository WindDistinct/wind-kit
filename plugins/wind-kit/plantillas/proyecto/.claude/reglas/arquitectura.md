# Arquitectura de referencia

> **Alcance:** proyectos nuevos y módulos nuevos de proyectos que ya la usan. En proyectos existentes con otra estructura, **manda la estructura actual** (principio 5); un cambio de arquitectura requiere un ADR aprobado.
>
> Léelo al crear un proyecto, un módulo o una funcionalidad nueva, o cuando dudes dónde va algo.

---

## Backend (FastAPI)

### Estructura: por módulo de dominio, 2 capas
```
app/
  main.py              crea la app, registra routers y handlers de errores
  core/
    config.py          configuración desde variables de entorno
    db.py              conexiones: PostgreSQL (sesión), Redis, MongoDB
    seguridad.py       autenticación, usuario actual
    errores.py         excepciones de dominio + handler central
  pedidos/
    router.py          HTTP: recibe, valida (schemas), llama al servicio, responde
    service.py         reglas de negocio; usa el ORM y los clientes directamente
    schemas.py         Pydantic de entrada y salida
    models.py          modelos ORM
    repository.py      OPCIONAL: solo si una consulta se repite o es compleja
tests/
  conftest.py          fixtures: cliente, BD de prueba, usuarios
  pedidos/
    test_service.py    unitarios
    test_router.py     integración
```

### Responsabilidades
| Capa | Hace | No hace |
|---|---|---|
| `router` | Declara ruta, autenticación y permisos (`Depends`); convierte schemas | Reglas de negocio, consultas |
| `service` | Reglas de negocio, consultas, transacciones | Conocer HTTP (`Request`, `HTTPException`, códigos de estado) |
| `repository` | Consultas reutilizadas o complejas | Reglas de negocio |

### Patrones
**1. Dependencias con `Depends`.** Sesión de BD, clientes de Redis/Mongo, usuario actual y servicios se inyectan. En los tests se reemplazan con `app.dependency_overrides`.
```python
@router.get("/pedidos/{pedido_id}", response_model=PedidoRespuesta)
def obtener(pedido_id: int, usuario=Depends(usuario_actual), db=Depends(sesion_db)):
    return pedidos_service.obtener(db, pedido_id, usuario)
```

**2. Schemas de entrada y salida separados.** Nunca se devuelve ni se recibe el modelo ORM.
```python
class PedidoCrear(BaseModel):       # lo que el cliente puede enviar
    producto_id: int
    cantidad: int = Field(gt=0)

class PedidoRespuesta(BaseModel):   # lo que el cliente puede ver
    id: int
    estado: str
    fecha: datetime
```

**3. Servicios sin HTTP.** El servicio lanza excepciones de dominio; un handler central las traduce.
```python
# core/errores.py
class NoEncontrado(Exception): ...
class SinPermiso(Exception): ...
# handler: NoEncontrado → 404, SinPermiso → 403, con un mensaje sin detalles internos

# pedidos/service.py
def obtener(db, pedido_id, usuario):
    pedido = db.get(Pedido, pedido_id)
    if pedido is None:
        raise NoEncontrado("Pedido no encontrado")
    if pedido.usuario_id != usuario.id:
        raise SinPermiso()
    return pedido
```

### Redis y MongoDB
- Clientes creados en `core/db.py` e inyectados con `Depends`.
- Redis como caché: toda clave con TTL y con un prefijo por módulo (`pedidos:resumen:{id}`). Si Redis falla, el sistema sigue funcionando sin caché y lo registra en el log.
- Documentar en `docs/contexto/arquitectura.md` qué datos viven en PostgreSQL y cuáles en MongoDB, y por qué (ADR).

---

## Frontend (React)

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

### Tests de componentes: Vitest + Testing Library
- Se prueba lo que el usuario ve y hace (textos, botones, roles), no detalles internos (estado, nombres de funciones).
- La API se simula en el borde (`api.js` o el cliente HTTP), no dentro de los componentes.

---

## Entorno de tests
- `docker-compose.test.yml` en la raíz levanta PostgreSQL, Redis y MongoDB con las **mismas versiones que producción** y puertos distintos a los de desarrollo.
- Levantar: `docker compose -f docker-compose.test.yml up -d` · Bajar: `docker compose -f docker-compose.test.yml down -v`
- La configuración de tests apunta solo a esos servicios mediante `TEST_DATABASE_URL`, `TEST_REDIS_URL` y `TEST_MONGO_URL`. La CI (`verificar.yml`) usa las mismas variables y puertos, así que los tests corren igual en local y en la CI.
