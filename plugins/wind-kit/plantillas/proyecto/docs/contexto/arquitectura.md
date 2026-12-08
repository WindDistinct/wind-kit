# Arquitectura

## Módulos
<!-- | Módulo/carpeta | Responsabilidad | Depende de | -->

## Puntos de entrada
<!-- App FastAPI, routers, main de React, rutas. -->

## Modelos de datos
<!-- Entidades principales y relaciones. -->

## Autenticación y autorización
<!-- Cómo se autentica, dónde se verifican permisos. -->

## Integraciones externas
<!-- Base de datos, servicios, colas, APIs de terceros. -->

## Flujo principal
```mermaid
flowchart LR
  UI[React] --> API[FastAPI] --> DB[(Base de datos)]
```

## Zonas frágiles
<!-- Código sin tests, duplicado o con patrones inconsistentes. -->
