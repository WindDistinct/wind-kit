"""Prueba del script de instalación. Ejecutar antes de publicar una versión:

    py tests/test_instalar.py

Sale con código 1 si algún caso no se comporta como se espera.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1] / "plugins" / "wind-kit"
SCRIPT = PLUGIN / "scripts" / "instalar.py"
PLANTILLA = PLUGIN / "plantillas" / "proyecto" / ".claude" / "settings.json"
VERSION = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]


def ejecutar(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=repo,
                          capture_output=True, text=True, encoding="utf-8")


def repo_vacio(base: Path, nombre: str) -> Path:
    repo = base / nombre
    (repo / ".git").mkdir(parents=True)
    return repo


def casos(base: Path):
    # Repo nuevo: crea ambos archivos. Sin .pre-commit-config.yaml no llama a pip.
    repo = repo_vacio(base, "nuevo")
    r = ejecutar(repo)
    settings = repo / ".claude" / "settings.json"
    yield "nuevo: sale con 0", r.returncode == 0
    yield "nuevo: settings igual a la plantilla", settings.read_bytes() == PLANTILLA.read_bytes()
    registro = json.loads((repo / ".claude" / "wind-kit.json").read_text(encoding="utf-8"))
    yield "nuevo: registra la versión del plugin", registro.get("version") == VERSION
    yield "nuevo: registra la fecha", len(registro.get("instalado", "")) == 10
    yield "nuevo: avisa que no hay pre-commit", "sin .pre-commit-config.yaml" in r.stdout

    # --repo-kit cambia el marketplace.
    repo = repo_vacio(base, "otro-kit")
    r = ejecutar(repo, "--repo-kit", "mi-org/wind-kit")
    datos = json.loads((repo / ".claude" / "settings.json").read_text(encoding="utf-8"))
    yield "repo-kit: sale con 0", r.returncode == 0
    yield "repo-kit: cambia el marketplace", \
        datos["extraKnownMarketplaces"]["wind-kit"]["source"]["repo"] == "mi-org/wind-kit"

    # Nunca sobrescribe.
    repo = repo_vacio(base, "existente")
    (repo / ".claude").mkdir()
    (repo / ".claude" / "settings.json").write_text("propio", encoding="utf-8")
    (repo / ".claude" / "wind-kit.json").write_text("propio", encoding="utf-8")
    r = ejecutar(repo, "--sin-pre-commit")
    yield "existente: sale con 0", r.returncode == 0
    yield "existente: conserva settings", (repo / ".claude" / "settings.json").read_text(encoding="utf-8") == "propio"
    yield "existente: conserva wind-kit.json", (repo / ".claude" / "wind-kit.json").read_text(encoding="utf-8") == "propio"

    # Entradas inválidas: no escribe nada.
    repo = repo_vacio(base, "invalido")
    for valor in ("mi-org", "a/b/c", 'x/y", "malo'):
        r = ejecutar(repo, "--repo-kit", valor)
        yield f"rechaza --repo-kit {valor}", r.returncode == 1
    yield "invalido: no escribe nada", not (repo / ".claude").exists()

    fuera = base / "sin-git"
    fuera.mkdir()
    r = ejecutar(fuera)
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
