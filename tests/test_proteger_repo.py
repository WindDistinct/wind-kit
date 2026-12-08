"""Prueba del hook de protección. Ejecutar antes de publicar una versión:

    py tests/test_proteger_repo.py

Sale con código 1 si algún comando no se comporta como se espera.
"""
import json
import subprocess
import sys
from pathlib import Path

HOOK = Path(__file__).resolve().parents[1] / "plugins" / "wind-kit" / "scripts" / "proteger-repo.py"

DEBEN_PASAR = [
    "git status",
    "git diff main...HEAD",
    "git log --oneline",
    "git add -A",
    "git switch -c feat/1-ejemplo",
    "git checkout -b feat/2-ejemplo",
    "git checkout main",
    "gh issue view 1 --json title,body",
    "gh pr list --head feat/1 --state merged",
    "gh run view 2 --log-failed",
    "gh release view --repo gitleaks/gitleaks --json tagName",
    "py -m pytest",
    "docker compose -f docker-compose.test.yml up -d",
    "cat CLAUDE.md",
    "echo high quality",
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
    "git rebase main",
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
