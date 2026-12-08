#!/usr/bin/env python3
"""Copia las plantillas de proyecto de wind-kit al repo actual, sin que el agente
tenga que reescribirlas.

Uso (desde la raíz del repo):
    py -3 "<plugin>/scripts/copiar-plantillas.py"                  # solo muestra el estado
    py -3 "<plugin>/scripts/copiar-plantillas.py" --copiar         # copia todas las nuevas, menos los anexos
    py -3 "<plugin>/scripts/copiar-plantillas.py" --copiar a b ... # copia solo esas

Garantías:
- Nunca sobrescribe un archivo que ya existe.
- Nunca escribe los archivos protegidos del kit (.claude/settings*.json,
  .claude/wind-kit.json, .claude/hooks/, .claude/plugins/): esos los crea la persona.
- Solo copia archivos de plantillas/proyecto/ y solo dentro de un repo git.

El hook proteger-repo.py permite ejecutar este script; por eso estas garantías
viven aquí y no en el hook.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

PLANTILLAS = Path(__file__).resolve().parents[1] / "plantillas" / "proyecto"

PROTEGIDOS = {".claude/settings.json", ".claude/settings.local.json", ".claude/wind-kit.json"}
CARPETAS_PROTEGIDAS = (".claude/hooks/", ".claude/plugins/")
# Anexos por tecnología: solo se copian si se nombran (no todos aplican a cada proyecto).
ANEXOS = ".claude/reglas/stack/"


def es_protegido(relativa: str) -> bool:
    return relativa in PROTEGIDOS or relativa.startswith(CARPETAS_PROTEGIDAS)


def plantillas() -> list[str]:
    return sorted(p.relative_to(PLANTILLAS).as_posix() for p in PLANTILLAS.rglob("*") if p.is_file())


def estado(relativa: str, destino: Path) -> str:
    if es_protegido(relativa):
        return "protegido (lo crea la persona)"
    if (destino / relativa).exists():
        return "ya existe (integrar a mano)"
    # Un enlace simbólico en el camino podría sacar la copia del repo.
    if not (destino / relativa).resolve().is_relative_to(destino.resolve()):
        return "fuera del repo (enlace simbólico en la ruta)"
    texto = (PLANTILLAS / relativa).read_text(encoding="utf-8", errors="replace")
    if "<completar" in texto:
        return "nuevo, con <completar>"
    return "nuevo, anexo (copiar solo si aplica)" if relativa.startswith(ANEXOS) else "nuevo"


def main(argumentos: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    destino = Path.cwd()
    if not (destino / ".git").exists():
        print("ERROR: ejecútalo desde la raíz de un repo git.", file=sys.stderr)
        return 1

    copiar = "--copiar" in argumentos
    pedidas = [a.replace("\\", "/") for a in argumentos if a != "--copiar"]
    todas = plantillas()

    desconocidas = [a for a in pedidas if a not in todas]
    if desconocidas:
        print("ERROR: no son plantillas de proyecto: " + ", ".join(desconocidas), file=sys.stderr)
        return 1

    if not copiar:
        for relativa in todas:
            print(f"{relativa}: {estado(relativa, destino)}")
        return 0

    errores = 0
    for relativa in pedidas or [r for r in todas if not r.startswith(ANEXOS)]:
        situacion = estado(relativa, destino)
        if not situacion.startswith("nuevo"):
            # Pedirla explícitamente y no poder copiarla es un error; en "todas", se omite.
            if pedidas:
                print(f"NO COPIADO {relativa}: {situacion}", file=sys.stderr)
                errores += 1
            continue
        (destino / relativa).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(PLANTILLAS / relativa, destino / relativa)
        print(f"copiado {relativa}" + (" (completar campos)" if "completar" in situacion else ""))
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
