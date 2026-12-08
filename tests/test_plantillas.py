"""Prueba de las plantillas. Ejecutar antes de publicar una versión:

    py tests/test_plantillas.py

Los archivos del kit se copian sin cambios a todos los proyectos, así que no pueden
mencionar una tecnología concreta: eso va en los anexos de .claude/reglas/stack/.
"""
import re
import sys
from pathlib import Path

PROYECTO = Path(__file__).resolve().parents[1] / "plugins" / "wind-kit" / "plantillas" / "proyecto"
ARCHIVOS_DEL_KIT = sorted((PROYECTO / ".claude" / "reglas").glob("*.md")) + [PROYECTO / "docs" / "checklist-revision.md"]
TECNOLOGIAS = re.compile(
    r"\b(react|vue|angular|svelte|fastapi|django|flask|express|pydantic|sqlalchemy|alembic|"
    r"postgres(ql)?|mysql|mongo(db)?|redis|vitest|jest|pytest|tanstack)\b",
    re.IGNORECASE,
)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    errores = []
    for archivo in ARCHIVOS_DEL_KIT:
        for n, linea in enumerate(archivo.read_text(encoding="utf-8").splitlines(), 1):
            for m in TECNOLOGIAS.finditer(linea):
                errores.append(f"{archivo.relative_to(PROYECTO).as_posix()}:{n} menciona '{m.group(0)}'")
    for e in errores:
        print("FALLA", e)
    print(f"{len(ARCHIVOS_DEL_KIT)} archivos del kit revisados, {len(errores)} menciones de tecnologías")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
