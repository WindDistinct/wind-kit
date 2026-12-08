"""Prueba del script que copia las plantillas. Ejecutar antes de publicar una versión:

    py tests/test_copiar_plantillas.py

Sale con código 1 si algún caso no se comporta como se espera.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1] / "plugins" / "wind-kit"
SCRIPT = PLUGIN / "scripts" / "copiar-plantillas.py"
PLANTILLAS = PLUGIN / "plantillas" / "proyecto"


def ejecutar(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=repo,
                          capture_output=True, text=True, encoding="utf-8")


def repo_vacio(base: Path, nombre: str) -> Path:
    repo = base / nombre
    (repo / ".git").mkdir(parents=True)
    return repo


def casos(base: Path):
    # Sin --copiar no escribe nada.
    repo = repo_vacio(base, "estado")
    r = ejecutar(repo)
    yield "estado: sale con 0", r.returncode == 0
    yield "estado: marca settings.json como protegido", ".claude/settings.json: protegido" in r.stdout
    yield "estado: no escribe archivos", [p.name for p in repo.iterdir()] == [".git"]

    # --copiar sin archivos: copia todas menos las protegidas, idénticas a la plantilla.
    repo = repo_vacio(base, "todas")
    r = ejecutar(repo, "--copiar")
    tdd = ".claude/reglas/tdd.md"
    yield "todas: sale con 0", r.returncode == 0
    yield "todas: copia idéntico", (repo / tdd).read_bytes() == (PLANTILLAS / tdd).read_bytes()
    yield "todas: no crea settings.json", not (repo / ".claude" / "settings.json").exists()
    yield "todas: no copia los anexos", not (repo / ".claude" / "reglas" / "stack").exists()

    # Los anexos se copian solo si se nombran.
    repo = repo_vacio(base, "anexos")
    anexo = ".claude/reglas/stack/frontend-react.md"
    r = ejecutar(repo, "--copiar", anexo)
    yield "anexos: sale con 0", r.returncode == 0
    yield "anexos: copia el nombrado", (repo / anexo).read_bytes() == (PLANTILLAS / anexo).read_bytes()
    yield "anexos: solo ese", [p.name for p in (repo / ".claude" / "reglas" / "stack").iterdir()] == ["frontend-react.md"]
    r = ejecutar(repo_vacio(base, "estado-anexos"))
    yield "anexos: el estado los marca", f"{anexo}: nuevo, anexo" in r.stdout

    # Nunca sobrescribe.
    repo = repo_vacio(base, "existente")
    (repo / "CLAUDE.md").write_text("propio", encoding="utf-8")
    r = ejecutar(repo, "--copiar", "CLAUDE.md")
    yield "existente: sale con 1", r.returncode == 1
    yield "existente: conserva el contenido", (repo / "CLAUDE.md").read_text(encoding="utf-8") == "propio"
    r = ejecutar(repo, "--copiar")
    yield "existente: en 'todas' lo omite", (repo / "CLAUDE.md").read_text(encoding="utf-8") == "propio"

    # Rechaza archivos protegidos y rutas que no son plantillas.
    repo = repo_vacio(base, "rechazos")
    for pedido in (".claude/settings.json", "../fuera.md", ".claude\\wind-kit.json"):
        r = ejecutar(repo, "--copiar", pedido)
        yield f"rechaza {pedido}", r.returncode == 1
    yield "rechazos: no escribe nada", [p.name for p in repo.iterdir()] == [".git"]

    # Fuera de un repo git no hace nada.
    fuera = base / "sin-git"
    fuera.mkdir()
    r = ejecutar(fuera, "--copiar")
    yield "sin git: sale con 1", r.returncode == 1
    yield "sin git: no escribe nada", not any(fuera.iterdir())


def main() -> int:
    with tempfile.TemporaryDirectory() as temporal:
        resultados = list(casos(Path(temporal)))
    errores = [nombre for nombre, ok in resultados if not ok]
    for e in errores:
        print("FALLA", e)
    print(f"{len(resultados) - len(errores)}/{len(resultados)} casos correctos")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
