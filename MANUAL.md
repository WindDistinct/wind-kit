# Manual de wind-kit: trabajar con Claude Code

## Qué es esto
**wind-kit** es un plugin de Claude Code que ordena cómo lo usamos. La idea central: **el agente escribe; nosotros decidimos y respondemos por el código.**

- El agente no escribe código sin un plan aprobado y no asume nada: pregunta.
- El agente **no puede** hacer commit, push, descartar trabajo ni escribir en GitHub. Eso lo hacemos nosotros.
- Subagentes independientes revisan, prueban y auditan antes de cada PR.
- **No se mergea lo que no puedas explicar.**

Los principios completos están en `.claude/reglas/principios.md`. Ante un conflicto, la prioridad es: **Seguridad > Corrección > Claridad > Mínimo código > Performance**.

---

## Instalación
**Requisitos (Windows):** Claude Code, Git for Windows, Python con el lanzador `py`, GitHub CLI autenticado y Docker Desktop (para los tests con PostgreSQL, Redis y MongoDB).
```
winget install GitHub.cli
gh auth login
gh auth setup-git
```
`gh auth setup-git` permite que Claude Code descargue el plugin desde el repo privado.

**A. Primera vez en tu máquina:** agrega el marketplace e instala el plugin.
```
claude plugin marketplace add WindDistinct/wind-kit
claude plugin install wind-kit@wind-kit
```

**B. En cada repo nuevo (una sola vez, lo hace una persona):**
1. Abre Claude Code en la raíz del repo y ejecuta `/wind-kit:inicializar`. Copia las plantillas del plugin (reglas, `CLAUDE.md`, CI, pre-commit…), detecta el stack, te hace preguntas y te propone todo. No escribe nada sin tu aprobación.
2. Ejecuta tú el comando de instalación que te da al final (`py -3 ".../scripts/instalar.py"`). Crea `.claude/settings.json` y `.claude/wind-kit.json` (el agente no puede escribirlos) e instala y activa pre-commit. No sobrescribe nada que ya exista.
3. Prueba el bloqueo: pídele *"haz git commit"*. Debe responder que está bloqueado.
4. Revisa lo generado y haz el commit tú.
5. En GitHub → **Settings → Advanced Security** (puede llamarse "Code security"): activa **Dependabot alerts** y **Dependabot security updates**.

**C. Cada compañero, en cada repo que ya usa wind-kit:**
1. Al abrir el repo, acepta la confianza de la carpeta (así se registra el marketplace) y ejecuta `claude plugin install wind-kit@wind-kit --scope project`.
2. Activa la revisión local antes de cada commit (una vez por máquina y repo):
   ```
   py -m pip install pre-commit
   py -m pre_commit install
   ```
   No ejecutes `py -m pre_commit autoupdate` por tu cuenta: cambia las versiones de `.pre-commit-config.yaml`, y eso se hace a propósito, por PR.

**Actualizaciones:**
- Activa la actualización automática en `/plugin` → **Marketplaces** → `wind-kit`. Si no, actualiza con `/plugin marketplace update wind-kit`.
- Los comandos, subagentes y el hook se actualizan con el plugin. Las reglas, `CLAUDE.md` y la CI de cada repo se actualizan con `/wind-kit:actualizar-kit`.

> Ajustes personales (que no afecten al equipo) van en `.claude/settings.local.json`, que está ignorado por git.

---

## El flujo en un minuto
```
/wind-kit:ticket 42  →  confirmas alcance y criterios  →  apruebas el plan
   ↓
por cada paso: test rojo → código → tests en verde → lees el diff → commit (tú)
   ↓
/wind-kit:explicar  →  /wind-kit:revisar + /wind-kit:probar  →  corriges bloqueantes  →  /wind-kit:redactar pr  →  publicas (tú)
                       (o /wind-kit:verificar completo si toca auth, permisos, entradas,
                        dependencias, esquema o consultas, o si supera ~200 líneas)

Cambio trivial (sin efecto en comportamiento: error de tipeo, texto, formato):
el agente lo describe en una frase, das el OK y lo aplica sin ticket ni plan.
   ↓
CI en verde → merge (tú) → /wind-kit:ticket-cerrar
```

---

## TDD y arquitectura en breve
**TDD:** por cada criterio de aceptación, el agente escribe un test, te muestra que **falla**, escribe el código mínimo para que pase y luego limpia. Tu parte es leer los tests (son cortos y se parecen a los criterios) y confirmar que prueban lo que pediste. Reglas: `.claude/reglas/tdd.md`.

| Nivel | Cuándo |
|---|---|
| Unitario | Siempre |
| Integración (con BD real en Docker, si hay BD) | Siempre que haya backend |
| Componentes | Siempre que haya frontend |
| End-to-end | Solo flujos críticos, si el proyecto lo tiene configurado |

Las herramientas de cada nivel están en el anexo de cada tecnología. Si el proyecto tiene BD, antes de correr los tests de integración: `docker compose -f docker-compose.test.yml up -d`

**Reglas del kit y anexos por tecnología:**
- `.claude/reglas/` (principios, TDD, seguridad, migraciones, git, tickets) y `docs/checklist-revision.md` no mencionan ningún stack y son iguales en todos los proyectos. No se editan en el proyecto; los actualiza `/wind-kit:actualizar-kit`.
- `.claude/reglas/stack/` trae solo los anexos que aplican: `backend-fastapi`, `frontend-react`, `datos-postgresql`, `datos-mongodb`, `datos-redis`. Cada uno tiene reglas, herramientas de test, ítems del checklist y una arquitectura de referencia (proyectos nuevos; en los existentes manda su estructura actual).
- Una tecnología sin anexo (p. ej. Vue) usa solo `docs/contexto/convenciones.md`.
- Las excepciones del proyecto a las reglas del kit van en la sección **Ajustes del proyecto** de `CLAUDE.md`.

---

## Seguridad y CI
Hay tres capas de revisión automática:

| Cuándo | Qué | Dónde |
|---|---|---|
| Antes de cada commit (tu máquina) | Secretos (gitleaks), llaves privadas, lint | `.pre-commit-config.yaml` |
| En cada PR y push a `main` (GitHub) | Lint, tests con BD reales, dependencias vulnerables, secretos en el historial, código inseguro (Semgrep) | `.github/workflows/verificar.yml` |
| Siempre (GitHub) | Alertas y PRs de Dependabot cuando una dependencia tiene una vulnerabilidad | Configuración del repo |

- **Qué pone el PR en rojo:** cualquier fallo de lint o tests, un secreto, código inseguro de severidad alta y dependencias de npm con vulnerabilidades altas o críticas. pip-audit no distingue severidades, así que cualquier vulnerabilidad conocida en Python lo pone en rojo.
- **Regla del equipo:** con plan Free en repos privados, GitHub no puede impedir un merge con la CI en rojo. **No se mergea en rojo.**
- **Bloqueo real en el despliegue:** el flujo de despliegue puede llamar a `verificar.yml` antes de desplegar. Si falla, no despliega:
  ```yaml
  jobs:
    verificar:
      uses: ./.github/workflows/verificar.yml
    desplegar:
      needs: verificar
      # ...pasos de despliegue
  ```
- **¿Falló la CI?** Ejecuta `/wind-kit:ci`: te explica qué falló, por qué y cómo corregirlo.
- **¿Se filtró un secreto?** Borrarlo del código no basta, porque queda en el historial. Hay que **rotarlo**: generar uno nuevo e invalidar el anterior.

---

## Comandos
| Comando | Para qué | Ejemplo |
|---|---|---|
| `/wind-kit:inicializar` | Instalar y configurar wind-kit en un repo nuevo | `/wind-kit:inicializar` |
| `/wind-kit:actualizar-kit` | Llevar al repo los cambios de una versión nueva del kit | `/wind-kit:actualizar-kit` |
| `/wind-kit:actualizar-mapa` | Actualizar `docs/contexto/` con lo cambiado desde la última vez | `/wind-kit:actualizar-mapa` · `/wind-kit:actualizar-mapa completo` |
| `/wind-kit:ticket` | Empezar un issue: ticket local, preguntas, rama y plan | `/wind-kit:ticket 42` |
| `/wind-kit:ticket-retomar` | Retomar en una sesión nueva: dónde quedaste y qué sigue | `/wind-kit:ticket-retomar` |
| `/wind-kit:plan` | Planificar algo sin issue (o replanificar) | `/wind-kit:plan agregar paginación a /pedidos` |
| `/wind-kit:explicar` | Entender los cambios actuales; te hace 3 preguntas | `/wind-kit:explicar` |
| `/wind-kit:mensaje-commit` | Proponer el mensaje para lo que está en *staging* | `/wind-kit:mensaje-commit` |
| `/wind-kit:revisar` | Revisión de código independiente | `/wind-kit:revisar` |
| `/wind-kit:probar` | Correr tests con cobertura y escribir los que falten | `/wind-kit:probar` |
| `/wind-kit:auditar-seguridad` | Auditoría de seguridad de la rama o un módulo | `/wind-kit:auditar-seguridad backend/app/auth` |
| `/wind-kit:analizar-performance` | N+1, índices, async, React | `/wind-kit:analizar-performance` |
| `/wind-kit:verificar-requisitos` | ¿Se cumplió lo acordado en el ticket? | `/wind-kit:verificar-requisitos` |
| `/wind-kit:verificar` | Los 5 subagentes en paralelo, un informe | `/wind-kit:verificar` |
| `/wind-kit:redactar` | Texto del PR o de un comentario del issue | `/wind-kit:redactar pr` · `/wind-kit:redactar comentario` |
| `/wind-kit:ci` | Explica el último resultado de la CI de tu rama | `/wind-kit:ci` |
| `/wind-kit:ticket-cerrar` | Tras el merge: cierra el ticket, registra lecciones y propone mejoras al kit | `/wind-kit:ticket-cerrar` |
| `/wind-kit:aprender` | Explica un concepto con ejemplos de tu repo y te hace preguntas | `/wind-kit:aprender inyección de dependencias` |

**Subagentes** (`wind-kit:revisor`, `wind-kit:probador`…): solo reportan; tú decides qué se corrige. El único que escribe archivos es `wind-kit:probador`, y solo archivos de test.

---

## Ejemplo completo: issue #42 "Filtrar pedidos por fecha"

1. **`/wind-kit:ticket 42`**
   - El agente lee el issue y crea `.claude/tickets/42-filtrar-pedidos-por-fecha.md`.
   - Te pregunta: *"¿El rango incluye ambos extremos? ¿Qué pasa si la fecha inicial es mayor que la final? ¿Zona horaria?"*
   - Responde y confirma los criterios. Por ejemplo, *CA1: dado un rango válido, cuando consulto, entonces solo veo pedidos dentro del rango.*
   - Crea la rama `feat/42-filtrar-pedidos-por-fecha`.
2. **Plan.** El agente propone, por ejemplo:
   - Reutilizar el validador de rangos de `app/utils/fechas.py`.
   - Paso 1: test de CA1 → parámetro en el endpoint. Paso 2: test de errores → validación. Paso 3: filtro en la UI.
   - Impacto: el endpoint también lo usa el reporte mensual.
   - Lo apruebas y queda guardado en el ticket.
3. **Paso 1.**
   - El agente escribe el test y te muestra que **falla**. Luego implementa y el test pasa.
   - Te explica el cambio, lo deja en *staging* y propone `feat(pedidos): filtrar por rango de fechas`.
   - Lees el diff y haces el commit tú. La bitácora del ticket se actualiza sola.
4. **Al día siguiente:** `/wind-kit:ticket-retomar` → *"Paso 1 listo; sigue el paso 2. El autor comentó en el issue que el rango máximo es de 1 año."*
5. **Al terminar:** `/wind-kit:explicar` y respondes sus 3 preguntas sin ayuda. Luego `/wind-kit:verificar` → *"Requiere cambios: 1 bloqueante (el endpoint no valida que el pedido sea del usuario)."* Lo corriges y vuelves a verificar.
6. **`/wind-kit:redactar pr`.** Reescribes "Qué cambia" con tus palabras y publicas el PR.
7. **CI en verde → merge → `/wind-kit:ticket-cerrar`.** Registra las lecciones del ticket. Por ejemplo, propone añadir a las reglas: *"preguntar siempre la zona horaria en filtros de fecha"*.

---

## Qué hacer si…
| Situación | Qué hacer |
|---|---|
| El hook bloqueó un comando | Es lo esperado. Ejecútalo tú si corresponde. |
| El hook **no** bloquea un `git commit` | Verifica `py -3 --version`. Revisa con `/hooks` en Claude Code que el hook esté registrado. Reinicia la sesión. |
| El agente se desvía o el diff es enorme | Interrúmpelo con `Esc`. Descarta tú (`git restore`), ajusta el ticket y vuelve a `/wind-kit:plan`. |
| Se cerró la sesión | `/wind-kit:ticket-retomar` |
| El agente no conoce un módulo o el contexto está desactualizado | `/wind-kit:actualizar-mapa` (o `completo`) |
| Pregunta demasiado o muy poco | Agrega una precisión al principio 1 en "Ajustes del proyecto" de `CLAUDE.md` |
| `/wind-kit:verificar` tarda mucho | Usa solo el subagente que necesites (`/wind-kit:revisar`, `/wind-kit:probar`…) |
| `gh` falla | `gh auth status`. Si no estás autenticado, `gh auth login`. |
| Los tests de integración no conectan | Abre Docker Desktop y ejecuta `docker compose -f docker-compose.test.yml up -d`. Verifica con `ps`. |
| La CI falló | `/wind-kit:ci` |
| El ticket cambia la base de datos | El plan debe marcarlo como cambio de esquema y decir si es destructivo. Revisa la migración tú mismo (reglas en `.claude/reglas/migraciones.md` y en el anexo de la BD). |
| El agente quiere cambiar sus propios permisos o el hook | No puede: están bloqueados. Los permisos se cambian en `.claude/settings.json` por PR; el hook, en el repo de wind-kit con una versión nueva. |
| No entiendes un concepto que aparece en el código | `/wind-kit:aprender <tema>` |
| El pre-commit bloqueó tu commit por un secreto | Quita el secreto y muévelo a una variable de entorno. Si ya estaba en un commit anterior, rótalo. |
| Un hallazgo de seguridad parece falso positivo | Pídele al agente que lo explique. Silenciarlo requiere justificación escrita en el ticket y aprobación. |
| El agente quiere borrar o cambiar un test para que pase | No lo apruebes sin entender por qué. Pídele que explique qué comportamiento cambió. |
| Un comando `/wind-kit:...` no aparece | Revisa en `/plugin` que wind-kit esté instalado y habilitado (pestaña **Errors** si algo falla). Luego `/reload-plugins`. |
| Hay una versión nueva de wind-kit | `/plugin marketplace update wind-kit` y luego `/wind-kit:actualizar-kit` en cada repo. |
| Quieres cambiar una regla solo en este proyecto | Agrégala en "Ajustes del proyecto" de `CLAUDE.md` y súbela por PR. No edites `.claude/reglas/`: `/wind-kit:actualizar-kit` lo reemplaza. |
| Quieres cambiar algo para todos los proyectos | Cámbialo en el repo de wind-kit, sube la versión y publícala (ver `README.md`). |

---

## Estructura
**En el plugin (repo wind-kit, versionado):**
```
plugins/wind-kit/
  skills/               comandos /wind-kit:...
  agents/               subagentes de verificación (wind-kit:...)
  hooks/hooks.json      registra el hook de protección
  scripts/              proteger-repo.py (bloquea git, GitHub y cambios al kit)                        copiar-plantillas.py (copia las plantillas sin sobrescribir)
                        instalar.py (lo ejecuta la persona: archivos protegidos y pre-commit)
  plantillas/           ticket, CLAUDE.md por carpeta, docker-compose.test.yml
    proyecto/           todo lo que /wind-kit:inicializar copia a cada repo
      .claude/reglas/stack/   anexos por tecnología (se copian solo los que aplican)
  CHANGELOG.md          cambios por versión
```
**En cada proyecto (copiado de las plantillas):**
```
CLAUDE.md               instrucciones del agente (índice; se carga siempre)
.claude/
  reglas/               del kit (no se editan): principios, TDD, migraciones, seguridad, git/GitHub, tickets
    stack/              del kit: anexos de las tecnologías del proyecto
  settings.json         permisos + habilita el plugin wind-kit
  wind-kit.json         versión del kit instalada en este repo
  tickets/              tickets personales (ignorado por git)
docs/
  contexto/             mapa, glosario, convenciones, decisiones (ADR)
  checklist-revision.md del kit (no se edita)
.github/
  workflows/verificar.yml   CI: lint, tests, dependencias, secretos, Semgrep
  pull_request_template.md
.pre-commit-config.yaml     revisión local antes de cada commit
```
