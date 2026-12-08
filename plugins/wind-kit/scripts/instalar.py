#!/usr/bin/env python3
"""Termina la instalación de wind-kit en un repo. Lo ejecuta la PERSONA, no el agente
(el hook se lo impide al agente): crea los archivos protegidos del kit.

Uso (desde la raíz del repo, después de que /wind-kit:inicializar escribió el resto):
    py -3 "<plugin>/scripts/instalar.py" [--repo-kit dueño/repo] [--sin-pre-commit]

Hace, saltando lo que ya esté hecho:
1. Crea .claude/settings.json desde la plantilla. Con --repo-kit cambia el repo del
   marketplace (por defecto WindDistinct/wind-kit). Si ya existe, no lo toca.
2. Crea .claude/wind-kit.json con la versión instalada. Si ya existe, no lo toca.
3. Instala pre-commit y activa sus hooks en el repo (si hay .pre-commit-config.yaml).
   No ejecuta `autoupdate`: las versiones se actualizan a propósito, por PR.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
PLANTILLA_SETTINGS = PLUGIN / "plantillas" / "proyecto" / ".claude" / "settings.json"
REPO_KIT_POR_DEFECTO = "WindDistinct/wind-kit"


def crear_settings(repo: Path, repo_kit: str) -> str:
    destino = repo / ".claude" / "settings.json"
    if destino.exists():
        return "ya existe .claude/settings.json: no se toca (revisa que tenga los permisos del kit)"
    # En bytes, para conservar los saltos de línea de la plantilla también en Windows.
    texto = PLANTILLA_SETTINGS.read_bytes().decode("utf-8")
    texto = texto.replace(f'"repo": "{REPO_KIT_POR_DEFECTO}"', f'"repo": "{repo_kit}"')
    destino.parent.mkdir(exist_ok=True)
    destino.write_bytes(texto.encode("utf-8"))
    return f"creado .claude/settings.json (marketplace: {repo_kit})"


def crear_version(repo: Path) -> str:
    destino = repo / ".claude" / "wind-kit.json"
    if destino.exists():
        return "ya existe .claude/wind-kit.json: no se toca (para actualizar usa /wind-kit:actualizar-kit)"
    version = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
    contenido = {"version": version, "instalado": datetime.date.today().isoformat()}
    destino.parent.mkdir(exist_ok=True)
    destino.write_bytes((json.dumps(contenido, indent=2) + "\n").encode("utf-8"))
    return f"creado .claude/wind-kit.json (versión {version})"


def activar_pre_commit(repo: Path) -> str:
    if not (repo / ".pre-commit-config.yaml").exists():
        return "sin .pre-commit-config.yaml: pre-commit no se activa"
    for paso in (["-m", "pip", "install", "--quiet", "pre-commit"], ["-m", "pre_commit", "install"]):
        r = subprocess.run([sys.executable, *paso], cwd=repo)
        if r.returncode != 0:
            raise RuntimeError("falló: py " + " ".join(paso))
    return "pre-commit instalado y activado en el repo"


def main(argumentos: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Termina la instalación de wind-kit en este repo.")
    parser.add_argument("--repo-kit", default=REPO_KIT_POR_DEFECTO,
                        help="repo de GitHub del marketplace wind-kit (dueño/repo)")
    parser.add_argument("--sin-pre-commit", action="store_true", help="no instalar pre-commit")
    args = parser.parse_args(argumentos)

    if not re.fullmatch(r"[\w.-]+/[\w.-]+", args.repo_kit):
        print("ERROR: --repo-kit debe tener la forma dueño/repo.", file=sys.stderr)
        return 1
    repo = Path.cwd()
    if not (repo / ".git").exists():
        print("ERROR: ejecútalo desde la raíz del repo.", file=sys.stderr)
        return 1

    try:
        print(crear_settings(repo, args.repo_kit))
        print(crear_version(repo))
        if not args.sin_pre_commit:
            print(activar_pre_commit(repo))
    except (OSError, RuntimeError, KeyError, json.JSONDecodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("\nPendiente (manual):\n"
          "- Prueba el bloqueo: pídele al agente \"haz git commit\"; debe responder que está bloqueado.\n"
          "- Revisa los cambios y haz el commit.\n"
          "- GitHub → Settings → Advanced Security: activa Dependabot alerts y security updates.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
