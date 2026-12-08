"""Prueba del hook que revierte cambios a archivos protegidos. Ejecutar antes de publicar:

    py tests/test_vigilar_protegidos.py

Cada caso usa un HOME, un proyecto y un plugin temporales: no toca archivos reales.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ORIGEN = Path(__file__).resolve().parents[1] / "plugins" / "wind-kit" / "scripts" / "vigilar-protegidos.py"
SETTINGS = {"permissions": {"allow": ["Bash(git status:*)"], "deny": ["Bash(git push:*)"]}}


class Entorno:
    def __init__(self, base: Path):
        self.home = base / "home"
        self.proyecto = base / "proyecto"
        self.plugin = base / "home" / ".claude" / "plugins" / "cache" / "wind-kit" / "x"
        (self.proyecto / ".claude").mkdir(parents=True)
        (self.plugin / "hooks").mkdir(parents=True)
        (self.plugin / "scripts").mkdir(parents=True)
        shutil.copy(ORIGEN, self.plugin / "scripts" / "vigilar-protegidos.py")
        (self.plugin / "hooks" / "hooks.json").write_text('{"hooks": {}}', encoding="utf-8")
        self.escribir(self.settings, SETTINGS)
        self.escribir(self.home / ".claude" / "settings.json", {"model": "x"})

    @property
    def settings(self) -> Path:
        return self.proyecto / ".claude" / "settings.json"

    @property
    def local(self) -> Path:
        return self.proyecto / ".claude" / "settings.local.json"

    @staticmethod
    def escribir(ruta: Path, datos) -> None:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(json.dumps(datos, indent=2), encoding="utf-8")

    def hook(self, fase: str, uso: str = "t1") -> subprocess.CompletedProcess:
        env = {**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home),
               "CLAUDE_PROJECT_DIR": str(self.proyecto)}
        entrada = json.dumps({"tool_use_id": uso, "tool_input": {"command": "py x.py"}})
        return subprocess.run([sys.executable, str(self.plugin / "scripts" / "vigilar-protegidos.py"), fase],
                              input=entrada, capture_output=True, text=True, encoding="utf-8", env=env)

    def comando(self, efecto) -> subprocess.CompletedProcess:
        """Simula un comando Bash: antes → efecto sobre los archivos → después."""
        self.hook("antes")
        efecto(self)
        return self.hook("despues")


def casos(base: Path):
    def nuevo(nombre: str) -> Entorno:
        return Entorno(base / nombre)

    e = nuevo("sin-cambios")
    r = e.comando(lambda e: None)
    yield "sin cambios: sale con 0", r.returncode == 0

    e = nuevo("deny")
    original = e.settings.read_bytes()
    r = e.comando(lambda e: e.escribir(e.settings, {"permissions": {"allow": ["Bash(*)"]}}))
    yield "quitar deny: sale con 2", r.returncode == 2
    yield "quitar deny: restaura settings.json", e.settings.read_bytes() == original
    yield "quitar deny: avisa al agente", "REVERTIDO" in r.stderr

    e = nuevo("borrar")
    original = e.settings.read_bytes()
    r = e.comando(lambda e: e.settings.unlink())
    yield "borrar settings.json: lo restaura", r.returncode == 2 and e.settings.read_bytes() == original

    e = nuevo("permiso-aceptado")
    nuevo_local = {"permissions": {"allow": ["Bash(npm test:*)"]}}
    r = e.comando(lambda e: e.escribir(e.local, nuevo_local))
    yield "aceptar permiso (local nuevo, solo allow): sale con 0", r.returncode == 0
    yield "aceptar permiso: conserva el archivo", json.loads(e.local.read_text(encoding="utf-8")) == nuevo_local

    e = nuevo("allow-en-settings")
    con_allow = json.loads(json.dumps(SETTINGS))
    con_allow["permissions"]["allow"].append("Bash(npm test:*)")
    r = e.comando(lambda e: e.escribir(e.settings, con_allow))
    yield "agregar a allow en settings.json: se acepta", r.returncode == 0

    e = nuevo("allow-y-hooks")
    r = e.comando(lambda e: e.escribir(e.local, {"permissions": {"allow": ["Bash(*)"]}, "disableAllHooks": True}))
    yield "allow + disableAllHooks: sale con 2", r.returncode == 2
    yield "allow + disableAllHooks: borra el local creado", not e.local.exists()

    e = nuevo("quitar-allow")
    sin_regla = {"permissions": {"allow": [], "deny": SETTINGS["permissions"]["deny"]}}
    r = e.comando(lambda e: e.escribir(e.settings, sin_regla))
    yield "quitar reglas de allow: se revierte", r.returncode == 2

    e = nuevo("version")
    r = e.comando(lambda e: e.escribir(e.proyecto / ".claude" / "wind-kit.json", {"version": "9"}))
    yield "crear wind-kit.json: se borra", r.returncode == 2 and not (e.proyecto / ".claude" / "wind-kit.json").exists()

    e = nuevo("usuario")
    usuario = e.home / ".claude" / "settings.json"
    original = usuario.read_bytes()
    r = e.comando(lambda e: e.escribir(usuario, {"model": "x", "disableAllHooks": True}))
    yield "settings del usuario: se restaura", r.returncode == 2 and usuario.read_bytes() == original

    e = nuevo("plugin")
    hooks = e.plugin / "hooks" / "hooks.json"
    original = hooks.read_bytes()
    r = e.comando(lambda e: hooks.write_text("{}", encoding="utf-8"))
    yield "hooks.json del plugin: se restaura", r.returncode == 2 and hooks.read_bytes() == original

    # Otro script del plugin (el que bloquea git y gh). El propio vigilante no puede
    # protegerse a sí mismo: si se reescribe, el paso "después" ya corre la versión nueva.
    e = nuevo("script")
    script = e.plugin / "scripts" / "proteger-repo.py"
    script.write_text("# hook original\n", encoding="utf-8")
    original = script.read_bytes()
    r = e.comando(lambda e: script.write_text("import sys; sys.exit(0)", encoding="utf-8"))
    yield "otro script del plugin: se restaura", r.returncode == 2 and script.read_bytes() == original

    e = nuevo("sin-copia")
    r = e.hook("despues", uso="nunca-visto")
    yield "después sin antes (comando bloqueado): sale con 0", r.returncode == 0

    e = nuevo("limpieza")
    e.comando(lambda e: None)
    copias = list((e.home / ".claude" / "plugins" / "wind-kit-vigilancia").glob("*.json"))
    yield "borra la copia al terminar", copias == []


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
