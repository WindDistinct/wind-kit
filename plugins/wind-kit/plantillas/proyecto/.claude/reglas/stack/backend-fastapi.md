# Backend FastAPI

> Anexo del kit para proyectos con backend FastAPI. No lo edites: los ajustes del proyecto van en `CLAUDE.md` ("Ajustes del proyecto").
> La arquitectura de referencia aplica a proyectos y módulos nuevos; en proyectos existentes con otra estructura manda la actual (`docs/contexto/convenciones.md`).

## Reglas
- Validar toda entrada con modelos Pydantic; nada de `dict` sin tipar en endpoints. Schemas de entrada y salida separados.
- Autenticación y autorización como dependencias explícitas en cada router/endpoint, también a nivel de recurso.
- CORS con orígenes explícitos; nunca `*` con credenciales.
- Endpoints `async` solo con librerías async; no bloquear el event loop con I/O síncrono.
- Listados siempre paginados.

## Tests
| Nivel | Herramienta |
|---|---|
| Unitario (reglas de negocio de los servicios) | pytest |
| Integración (endpoint + servicios reales: validación, permisos, consultas) | pytest + `TestClient`/`httpx` |

- Las dependencias (sesión de BD, clientes, usuario actual) se reemplazan en los tests con `app.dependency_overrides`.

## Checklist de revisión
- [ ] Seguridad: toda entrada validada con Pydantic; endpoints nuevos con autenticación y autorización como dependencias.
- [ ] Performance: sin I/O bloqueante dentro de endpoints `async`.

## Arquitectura de referencia

### Estructura: por módulo de dominio, 2 capas
```
app/
  main.py              crea la app, registra routers y handlers de errores
  core/
    config.py          configuración desde variables de entorno
    db.py              conexiones a las bases de datos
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
**1. Dependencias con `Depends`.** Sesión de BD, clientes, usuario actual y servicios se inyectan.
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
