# CLAUDE.md

Este archivo orienta a Claude Code (claude.ai/code) cuando trabaja con el código de este repositorio.

## Qué es

CV web personal (ingeniero DevOps) servido tal cual desde la raíz de `main` por GitHub Pages (`.nojekyll`). HTML + CSS + JS *vanilla*: sin framework, sin *build step*, sin `package.json`, sin peticiones a terceros en *runtime* (fuentes *self-hosted*). Contenido, documentación y commits en **español**. Antes de cualquier cambio visual, lee `README.md` (concepto «Infraestructura visible», tokens y contraste, decisiones descartadas).

## Reglas

Las reglas están en `.claude/rules/`. Claude Code las carga solas; las que llevan `paths:` solo se aplican al trabajar con esos ficheros.

| Fichero | Contenido | Ámbito |
| --- | --- | --- |
| `comandos.md` | Comandos, orden antes de un commit, particularidades de cada script | Siempre |
| `contenido.md` | `cv.md` como fuente y sus copias manuales; Markdown del PDF; diagrama, iconos y anclas | Siempre |
| `frontend.md` | Secciones del CSS, temas y color, script inline y `main.js` | `index.html`, `assets/**` |
| `estilo-codigo.md` | Directrices de estilo de HTML, CSS, JS, Python y Bash | Ficheros de código |
| `git.md` | Mensajes de commit, comprobaciones previas y publicación | Siempre |
| `validacion.md` | html-validate en Podman, sin Node.js; se apoya en `validacion.compose.yaml` | Siempre |

Si cambias una regla, cámbiala solo en su fichero: no la copies aquí.
