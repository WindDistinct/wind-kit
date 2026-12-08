#!/usr/bin/env python3
"""Hook PreToolUse: protege git y GitHub.

- git: bloquea lo que crea commits, publica o descarta trabajo.
- Kit: impide modificar por Bash los permisos, la configuración y el plugin wind-kit.
  Excepciones: comandos de solo lectura (cat, ls, grep...), ejecutar los scripts
  del propio plugin (copiar plantillas) y agregar líneas a .gitignore.
- gh (GitHub CLI): solo permite comandos de lectura (lista blanca).

Claude Code envía por stdin un JSON con el comando. Salir con código 2 bloquea
la ejecución y el mensaje de stderr se le muestra al agente.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

# --- git: subcomandos reservados a la persona -------------------------------
BLOQUEADOS_GIT = (
    "commit", "push", "restore", "reset", "merge", "rebase",
    "clean", "cherry-pick", "revert", "am", "filter-branch", "filter-repo",
    "update-ref", "gc", "prune",
)

# "git", opciones globales opcionales (-C ruta, -c k=v, --algo), luego el subcomando.
GIT = r"\bgit\b(?:\s+(?:-[Cc]\s+\S+|--?[\w-]+(?:=\S+)?))*\s+"

REGLAS_GIT = [
    # (?![\w-]): el subcomando completo; `merge-base` o `am-algo` son otros comandos.
    (re.compile(GIT + r"(" + "|".join(map(re.escape, BLOQUEADOS_GIT)) + r")(?![\w-])"),
     "git {0} está reservado a la persona."),
    # stash list/show solo leen; cualquier otro stash guarda, aplica o borra trabajo.
    (re.compile(GIT + r"(stash)\b(?!\s+(?:list|show)\b)"),
     "git {0} (salvo list y show) está reservado a la persona."),
    (re.compile(GIT + r"branch\b[^;&|\n]*\s(-d|-D|--delete)\b"),
     "Borrar ramas está reservado a la persona."),
    (re.compile(GIT + r"checkout\b[^;&|\n]*(\s--\s|\s\.(\s|$))"),
     "git checkout sobre archivos descarta cambios; está reservado a la persona."),
    (re.compile(GIT + r"switch\b[^;&|\n]*\s(--discard-changes|-f|--force)\b"),
     "Cambiar de rama descartando cambios está reservado a la persona."),
]

# --- gh: solo lectura ---------------------------------------------------------
PERMITIDOS_GH = {
    ("issue", "view"), ("issue", "list"), ("issue", "status"),
    ("pr", "view"), ("pr", "list"), ("pr", "diff"), ("pr", "status"), ("pr", "checks"),
    ("repo", "view"), ("label", "list"), ("auth", "status"),
    ("run", "list"), ("run", "view"), ("workflow", "list"), ("workflow", "view"),
    ("release", "list"), ("release", "view"),
}
GH = re.compile(r"(?:^|[\s;&|(`])gh\s+([\w-]+)(?:\s+([\w-]+))?")


# --- Archivos de protección del propio kit -----------------------------------
# El agente no puede tocarlos por Bash (Edit/Write ya están denegados en settings.json).
PROTEGIDOS = re.compile(
    r"\.claude[\\/]+(settings(\.local)?\.json|hooks\b|plugins\b|wind-kit\.json)"
    r"|\bclaude\s+plugin\b"
)

# --- Excepciones a PROTEGIDOS ---------------------------------------------------
# Solo eximen de PROTEGIDOS; las reglas de git y gh se aplican igual.

# Scripts del propio plugin que el agente puede ejecutar. Su ruta está bajo
# ~/.claude/plugins/, así que sin esta excepción quedarían bloqueados. Cada script
# valida por su cuenta que no escribe en archivos protegidos.
SCRIPTS_PERMITIDOS = ("copiar-plantillas.py",)
CARPETA_SCRIPTS = Path(__file__).resolve().parent

# Un comando completo y nada más: py/python, la ruta del script y argumentos simples
# (sin redirecciones, tuberías, variables ni comillas).
INVOCAR_SCRIPT = re.compile(
    r"""^\s*(?:py(?:\s+-3)?|python3?)\s+("[^"]+"|'[^']+'|\S+)((?:\s+[\w.\-/\\:=]+)*)\s*$"""
)

# Agregar líneas a .gitignore (p. ej. `.claude/settings.local.json`): solo echo/printf
# con >> hacia .gitignore, uno o varios unidos por && o ;, sin variables ni subcomandos.
AGREGAR_GITIGNORE = re.compile(
    r"""^\s*(?:echo|printf)\s+[^$`<>|&;()\n]*?\s*>>\s*(?:\./)?\.gitignore\s*$"""
)


# Lectura: un solo comando de solo lectura, sin redirecciones, tuberías, encadenados,
# variables ni subcomandos. find, sin las opciones que ejecutan, borran o escriben.
SOLO_LECTURA = re.compile(r"^\s*(?:cat|ls|head|tail|grep|find|wc|diff)(?:\s+[^<>|;&$`()\r\n]*)?$")
OPCIONES_QUE_ESCRIBEN = re.compile(r"\s-(?:exec|execdir|ok|okdir|delete|fprint0?|fprintf|fls)\b")


def es_solo_lectura(comando: str) -> bool:
    return bool(SOLO_LECTURA.match(comando)) and not OPCIONES_QUE_ESCRIBEN.search(comando)


def ruta_local(texto: str) -> Path:
    """Convierte una ruta escrita en el comando en una ruta absoluta del sistema."""
    texto = texto.strip("\"'")
    # Git Bash: /c/Users/... → C:/Users/...
    texto = re.sub(r"^/([a-zA-Z])/", r"\1:/", texto)
    return Path(texto).expanduser().resolve()


def es_script_permitido(comando: str) -> bool:
    m = INVOCAR_SCRIPT.match(comando)
    if not m:
        return False
    try:
        ruta = ruta_local(m.group(1))
    except (OSError, RuntimeError, ValueError):
        return False
    return any(ruta == CARPETA_SCRIPTS / nombre for nombre in SCRIPTS_PERMITIDOS)


def es_agregar_gitignore(comando: str) -> bool:
    partes = re.split(r"&&|;|\n", comando)
    return all(AGREGAR_GITIGNORE.match(p) for p in partes)


def toca_protegidos(comando: str) -> bool:
    if not PROTEGIDOS.search(comando):
        return False
    return not (es_solo_lectura(comando) or es_script_permitido(comando)
                or es_agregar_gitignore(comando))


def revisar_gh(comando: str) -> str | None:
    for m in GH.finditer(comando):
        grupo, accion = m.group(1), m.group(2) or ""
        if (grupo, accion) not in PERMITIDOS_GH:
            return (f"gh {grupo} {accion}".strip()
                    + " no está permitido: el agente solo lee GitHub. "
                    "Redacta el texto y pide a la persona que lo publique.")
    return None


def main() -> int:
    # En Windows la consola no usa UTF-8 por defecto: leer bytes y forzar UTF-8.
    sys.stderr.reconfigure(encoding="utf-8")
    entrada = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    try:
        datos = json.loads(entrada)
        comando = datos.get("tool_input", {}).get("command", "")
    except (json.JSONDecodeError, AttributeError):
        # Ante una entrada ilegible, revisarla tal cual (bloquea si menciona git/gh).
        comando = entrada

    if toca_protegidos(comando):
        print("BLOQUEADO: los permisos, la configuración y el plugin wind-kit "
              "(.claude/settings*.json, .claude/wind-kit.json, ~/.claude/plugins/, `claude plugin`) "
              "solo los gestiona la persona. Explica qué cambio propones y por qué.",
              file=sys.stderr)
        return 2

    for patron, mensaje in REGLAS_GIT:
        m = patron.search(comando)
        if m:
            print(f"BLOQUEADO: {mensaje.format(m.group(1))} "
                  "Indica a la persona qué ejecutar (y, si es un commit, propón el mensaje).",
                  file=sys.stderr)
            return 2

    motivo = revisar_gh(comando)
    if motivo:
        print(f"BLOQUEADO: {motivo}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
