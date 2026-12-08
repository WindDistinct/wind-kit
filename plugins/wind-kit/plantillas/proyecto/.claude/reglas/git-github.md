## Git
- Puedes: `status`, `diff`, `log`, `show`, `add`, crear y cambiar de rama.
- **No puedes**: `commit`, `push`, ni nada que descarte o reescriba trabajo (`restore`, `reset`, `stash`, `merge`, `rebase`, `clean`, borrar ramas).
- Al terminar un paso, deja los cambios en *staging* y propón el mensaje de commit (o `/wind-kit:mensaje-commit`). El commit lo hace la persona.
- El mensaje de cada commit de un ticket termina con `Refs #<N>` (el número de la rama `<tipo>/<N>-...`). El issue se cierra con `Closes #<N>` en la descripción del PR.

## GitHub
- Solo lectura mediante `gh` (`issue view/list`, `pr view/list/diff/checks`, `run list/view`, `workflow list/view`, `release list/view`). No creas, editas, comentas, cierras, relanzas ni cancelas nada.
- Para publicar algo, redacta el texto con `/wind-kit:redactar`; la persona lo publica.

El hook del plugin wind-kit (`proteger-repo.py`) hace cumplir estas reglas. Si bloquea un comando, no intentes rodearlo: indica a la persona qué ejecutar.
