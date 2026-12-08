---
disable-model-invocation: true
description: Explica en palabras simples el último resultado de la CI de la rama actual
---
Rama: la actual (o $ARGUMENTS si se indica otra rama o un número de ejecución).

1. Lista las últimas ejecuciones: `gh run list --branch <rama> --limit 5`.
2. Si la última falló, lee solo los pasos fallidos: `gh run view <id> --log-failed`.
3. Explícamelo como a alguien que está aprendiendo CI:
   - Qué paso falló (lint, tests, dependencias, secretos, código inseguro) y qué revisa ese paso.
   - La causa, con archivo:línea si aplica, en 2-3 líneas.
   - Si es de seguridad: qué riesgo real representa.
   - Si el fallo no viene de nuestro código (caída del servicio, límite de minutos, configuración), dilo claramente.
4. Propón la corrección, **sin aplicarla**. Si la única salida parece ser silenciar el hallazgo o desactivar un check, dímelo explícitamente y explica por qué; no lo propongas como primera opción.
5. Si todo está en verde, confírmalo en una línea.
