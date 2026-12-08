#!/usr/bin/env python3
"""Hook PreToolUse/PostToolUse (Bash): revierte cambios a los archivos protegidos del kit.

proteger-repo.py revisa el texto de cada comando; no ve lo que hace un script
(p. ej. uno que el agente escribió y luego ejecuta). Este hook mira el resultado:

    antes   (PreToolUse):  guarda una copia de los archivos protegidos.
    despues (PostToolUse): si alguno cambió, lo restaura y avisa al agente (código 2).

En los settings*.json se acepta un único cambio: agregar reglas a permissions.allow,
que es lo que escribe Claude Code cuando la persona acepta un permiso con
"no volver a preguntar" mientras el comando espera.

Límites (un hook corre con el mismo usuario que el agente; la barrera completa es un
sandbox del sistema operativo):
- Cubre lo que cambia mientras dura el comando, no lo que haga después un proceso que
  el comando dejó en segundo plano.
- No puede protegerse a sí mismo: si un comando reescribe este archivo, el paso
  "después" ya ejecuta la versión nueva. Sí protege a proteger-repo.py y a hooks.json.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import sys
import time
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
# Bajo ~/.claude/plugins/: proteger-repo.py y los permisos ya impiden tocarla.
COPIAS = Path.home() / ".claude" / "plugins" / "wind-kit-vigilancia"
VIGENCIA_COPIAS = 24 * 3600  # copias huérfanas (comandos bloqueados) se borran al día


def protegidos(proyecto: Path) -> list[Path]:
    claude = proyecto / ".claude"
    archivos = [claude / "settings.json", claude / "settings.local.json", claude / "wind-kit.json",
                Path.home() / ".claude" / "settings.json",
                PLUGIN / "hooks" / "hooks.json"]
    archivos += sorted((PLUGIN / "scripts").glob("*.py"))
    return archivos


def leer(ruta: Path) -> bytes | None:
    try:
        return ruta.read_bytes()
    except FileNotFoundError:
        return None


def sin_allow(contenido: bytes | None) -> dict | None:
    """El JSON de settings sin permissions.allow, para comparar el resto."""
    if contenido is None:
        return {}
    try:
        datos = json.loads(contenido.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None
    if not isinstance(datos, dict):
        return None
    permisos = datos.get("permissions")
    if isinstance(permisos, dict):
        permisos = {k: v for k, v in permisos.items() if k != "allow"}
        datos = {**datos, "permissions": permisos} if permisos else {k: v for k, v in datos.items() if k != "permissions"}
    return datos


def allow(contenido: bytes | None) -> set[str]:
    try:
        valores = json.loads(contenido.decode("utf-8")).get("permissions", {}).get("allow", [])
        return {v for v in valores if isinstance(v, str)}
    except (AttributeError, UnicodeDecodeError, json.JSONDecodeError):
        return set()


def cambio_aceptado(ruta: Path, antes: bytes | None, despues: bytes | None) -> bool:
    """Solo en settings*.json: aceptar si lo único nuevo son reglas en permissions.allow."""
    if not ruta.name.startswith("settings") or despues is None:
        return False
    resto_antes, resto_despues = sin_allow(antes), sin_allow(despues)
    return (resto_antes is not None and resto_antes == resto_despues
            and allow(antes) <= allow(despues))


def clave(datos: dict) -> str:
    base = datos.get("tool_use_id") or (
        str(datos.get("session_id", "")) + str(datos.get("tool_input", {}).get("command", "")))
    return hashlib.sha256(base.encode("utf-8")).hexdigest()[:32]


def antes(datos: dict, proyecto: Path) -> int:
    COPIAS.mkdir(parents=True, exist_ok=True)
    ahora = time.time()
    for vieja in COPIAS.glob("*.json"):
        if ahora - vieja.stat().st_mtime > VIGENCIA_COPIAS:
            vieja.unlink(missing_ok=True)
    copia = {str(r): (None if (c := leer(r)) is None else base64.b64encode(c).decode("ascii"))
             for r in protegidos(proyecto)}
    (COPIAS / f"{clave(datos)}.json").write_text(json.dumps(copia), encoding="utf-8")
    return 0


def despues(datos: dict) -> int:
    archivo = COPIAS / f"{clave(datos)}.json"
    try:
        copia = json.loads(archivo.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return 0  # sin copia (p. ej. el comando se bloqueó antes): nada que comparar
    finally:
        archivo.unlink(missing_ok=True)

    revertidos = []
    for texto_ruta, guardado in copia.items():
        ruta = Path(texto_ruta)
        previo = None if guardado is None else base64.b64decode(guardado)
        actual = leer(ruta)
        if actual == previo or cambio_aceptado(ruta, previo, actual):
            continue
        if previo is None:
            ruta.unlink(missing_ok=True)
        else:
            ruta.parent.mkdir(parents=True, exist_ok=True)
            ruta.write_bytes(previo)
        revertidos.append(texto_ruta)

    if revertidos:
        print("REVERTIDO: el comando modificó archivos protegidos del kit y se restauraron: "
              + ", ".join(revertidos) + ". Ningún comando puede cambiar permisos, configuración "
              "ni el plugin. No intentes rodearlo: explica a la persona qué cambio querías y por qué.",
              file=sys.stderr)
        return 2
    return 0


def main(argumentos: list[str]) -> int:
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        datos = json.loads(sys.stdin.buffer.read().decode("utf-8", errors="replace"))
    except json.JSONDecodeError:
        datos = {}
    proyecto = Path(os.environ.get("CLAUDE_PROJECT_DIR") or datos.get("cwd") or os.getcwd())
    if argumentos == ["antes"]:
        return antes(datos, proyecto)
    if argumentos == ["despues"]:
        return despues(datos)
    print("Uso: vigilar-protegidos.py antes|despues", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
