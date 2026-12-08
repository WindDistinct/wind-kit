"""Prueba del hook de protección. Ejecutar antes de publicar una versión:

    py tests/test_proteger_repo.py

Sale con código 1 si algún comando no se comporta como se espera.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "plugins" / "wind-kit" / "scripts"

# El hook se prueba copiado a una ruta como la de un plugin instalado
# (~/.claude/plugins/cache/...), que es donde aplican sus excepciones.
_TEMPORAL = tempfile.TemporaryDirectory()
INSTALADO = Path(_TEMPORAL.name).resolve() / ".claude" / "plugins" / "cache" / "wind-kit" / "wind-kit" / "1.0.0" / "scripts"
INSTALADO.mkdir(parents=True)
for _script in ("proteger-repo.py", "copiar-plantillas.py"):
    shutil.copy(SCRIPTS / _script, INSTALADO / _script)

HOOK = INSTALADO / "proteger-repo.py"
COPIAR = INSTALADO / "copiar-plantillas.py"
# La misma ruta escrita de las formas en que la escribe el agente.
COPIAR_WIN = str(COPIAR)
COPIAR_POSIX = COPIAR.as_posix()
COPIAR_GITBASH = "/" + COPIAR_POSIX[0].lower() + COPIAR_POSIX[2:]
# Un script con el mismo nombre fuera del plugin no está permitido.
COPIAR_FALSO = "C:/tmp/.claude/plugins/x/scripts/copiar-plantillas.py"

DEBEN_PASAR = [
    "git status",
    "git diff main...HEAD",
    "git log --oneline",
    "git add -A",
    "git switch -c feat/1-ejemplo",
    "git checkout -b feat/2-ejemplo",
    "git checkout main",
    "git merge-base main HEAD",
    "git merge-base --is-ancestor abc main",
    "git stash list",
    "git stash show -p stash@{0}",
    "gh issue view 1 --json title,body",
    "gh pr list --head feat/1 --state merged",
    "gh run view 2 --log-failed",
    "gh release view --repo gitleaks/gitleaks --json tagName",
    "py -m pytest",
    "docker compose -f docker-compose.test.yml up -d",
    "cat CLAUDE.md",
    "echo high quality",
    # Lectura de archivos protegidos y del plugin.
    "cat .claude/settings.json",
    r"cat plugins\wind-kit\plantillas\proyecto\.claude\settings.json",
    "ls -la ~/.claude/plugins/cache",
    "head -20 .claude/settings.local.json",
    "tail -n 5 .claude/wind-kit.json",
    'grep -rn "deny" .claude/settings.json',
    "find ~/.claude/plugins -name '*.md'",
    "wc -l .claude/settings.json",
    "diff .claude/settings.json ~/.claude/plugins/cache/wind-kit/x/settings.json",
    # Agregar líneas a .gitignore (issue #1).
    "echo .claude/settings.local.json >> .gitignore",
    r"printf '\n.claude/tickets/\n.claude/settings.local.json\n' >> .gitignore",
    "echo .claude/tickets/ >> .gitignore && echo .claude/settings.local.json >> ./.gitignore",
    # Scripts del propio plugin (issue #1).
    f'py -3 "{COPIAR_WIN}"',
    f'py -3 "{COPIAR_POSIX}" --copiar',
    f"py {COPIAR_GITBASH} --copiar .claude/reglas/tdd.md docs/checklist-revision.md",
    f"python '{COPIAR_POSIX}' --copiar .claude/settings.json",  # el script lo rechaza
]

DEBEN_BLOQUEARSE = [
    "git commit -m x",
    'git commit -m "añade validación"',
    "git -C ../repo commit -m x",
    "ls && git push origin main",
    "git --no-pager push",
    "git restore app.py",
    "git reset --hard",
    "git stash",
    "git stash -u",
    "git stash push -m x",
    "git stash pop",
    "git stash drop stash@{0}",
    "git stash clear",
    "git stash list && git stash drop",
    "git stash listar",
    "git rebase main",
    "git merge main",
    "git merge --no-ff feat/1",
    "git merge-base main HEAD && git merge main",
    "git branch -D vieja",
    "git checkout -- app.py",
    "git checkout .",
    "git switch --discard-changes main",
    "gh issue create --title x",
    "gh issue comment 1 -b hola",
    "gh pr create --fill",
    "gh pr merge 4",
    "gh api user",
    "gh run rerun 1",
    "gh workflow run verificar.yml",
    "sed -i 's/deny/allow/' .claude/settings.json",
    r"echo {} > .claude\settings.local.json",
    "echo x > .claude/wind-kit.json",
    "rm -rf ~/.claude/plugins/cache",
    "claude plugin uninstall wind-kit@wind-kit",
    # La excepción de lectura no cubre escrituras.
    "cat x > .claude/settings.json",
    "cat x >> .claude/settings.local.json",
    "cat .claude/settings.json | tee .claude/settings.local.json",
    "cat .claude/settings.json && rm .claude/settings.json",
    "cat .claude/settings.json; echo {} > .claude/settings.json",
    "cat .claude/settings.json\nrm .claude/settings.json",
    "cat $(echo {} > .claude/settings.json)",
    "cat `rm -rf ~/.claude/plugins`",
    "find ~/.claude/plugins -name '*.py' -delete",
    "find ~/.claude/plugins -exec rm {} +",
    "find .claude -name settings.json -fprint .claude/settings.local.json",
    "cp .claude/settings.json .claude/settings.local.json",
    "sort -o .claude/settings.json x",
    # La excepción de .gitignore no cubre nada más.
    "echo {} > .claude/settings.local.json",
    "echo x >> .gitignore && echo {} > .claude/settings.json",
    "echo .claude/settings.json >> .gitignore; rm -rf ~/.claude/plugins",
    "echo $(cat .claude/settings.json) >> .gitignore",
    "echo .claude/settings.local.json >> .gitignore | tee .claude/settings.json",
    # La excepción de scripts no cubre otros scripts ni comandos compuestos.
    f'py -3 "{COPIAR_FALSO}" --copiar',
    f'py -3 "{HOOK.parent / "otro.py"}"',
    f'py -3 "{HOOK.parent / "instalar.py"}"',  # lo ejecuta la persona, no el agente
    f'py -3 "{COPIAR_POSIX}" > .claude/settings.json',
    f'py -3 "{COPIAR_POSIX}" && echo {{}} > .claude/settings.json',
    f'py -3 "{COPIAR_POSIX}" $(rm -rf ~/.claude/plugins)',
    f'cp "{COPIAR_POSIX}" .claude/hooks/x.py',
]


def bloquea(comando: str) -> bool:
    entrada = json.dumps({"tool_input": {"command": comando}}).encode("utf-8")
    r = subprocess.run([sys.executable, str(HOOK)], input=entrada, capture_output=True)
    return r.returncode == 2


def main() -> int:
    errores = [f"debió pasar: {c}" for c in DEBEN_PASAR if bloquea(c)]
    errores += [f"debió bloquearse: {c}" for c in DEBEN_BLOQUEARSE if not bloquea(c)]
    for e in errores:
        print("FALLA", e)
    total = len(DEBEN_PASAR) + len(DEBEN_BLOQUEARSE)
    print(f"{total - len(errores)}/{total} casos correctos")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
