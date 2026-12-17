# CLAUDE.md

Este archivo orienta a Claude Code (claude.ai/code) cuando trabaja con el código de este repositorio.

## Qué es

CV web personal (ingeniero DevOps) servido tal cual desde la raíz de `main` por GitHub Pages (`.nojekyll`). HTML + CSS + JS *vanilla*: sin framework, sin *build step*, sin `package.json`, sin peticiones a terceros en *runtime* (fuentes *self-hosted*). Contenido, documentación y commits en **español**.

## Reglas para todo el repositorio

- `cv.md` es la fuente de verdad del contenido: cámbialo primero y sincroniza sus copias según `contenido.md`.
- **Cambio visual** = editar `assets/css/**`, `assets/img/**` o la estructura o las clases de `index.html`. Antes de uno, lee `README.md` §1 y §2 (concepto «Infraestructura visible», decisiones descartadas, tokens y contraste).
- Sangría de 2 espacios en HTML, CSS y JS; de 4 en Python (PEP 8). Sin tabuladores.
- Comentarios, docstrings y mensajes de error en español.
- Modifica `index.html`, `cv.md`, `llms.txt` y `assets/` con Read y Edit (o Write), nunca con `sed`, `awk` o `python` desde Bash. Única excepción: `./scripts/stamp.sh`.

## Reglas

Están en `.claude/rules/`. Claude Code carga las de «Siempre» al arrancar; cada una de las demás, cuando lees o editas con Read, Write o Edit un fichero de su columna «Se carga». Si vas a revisar o a responder sobre esos ficheros sin abrirlos con Read (por ejemplo, solo con `grep`), lee antes su regla.

| Fichero | Contenido | Se carga |
| --- | --- | --- |
| `comandos.md` | Comandos, qué pasos lleva cada commit, particularidades de cada script | Siempre |
| `git.md` | Mensajes de commit, `git add` y publicación | Siempre |
| `validacion.md` | html-validate en Podman, sin Node.js: comando y criterio | Siempre |
| `validacion-entorno.md` | Requisitos de Podman, SELinux y red; errores de entorno | `.claude/rules/validacion.compose.yaml` |
| `contenido.md` | `cv.md` y sus copias manuales; anclas; excepciones deliberadas | `cv.md`, `index.html`, `llms.txt` |
| `cv-markdown.md` | Markdown que admite el conversor del PDF | `cv.md`, `scripts/generate-cv.py` |
| `frontend.md` | Secciones del CSS, temas y color, JS, diagrama e iconos | `index.html`, `assets/css/**`, `assets/js/**`, `assets/img/**` |
| `estilo-html.md` | Estilo de `index.html` y del script inline | `index.html` |
| `estilo-css.md` | Estilo de `styles.css` | `assets/css/**` |
| `estilo-js.md` | Estilo de `main.js` | `assets/js/**` |
| `estilo-scripts.md` | Estilo de Python y Bash | `scripts/**` |

Si cambias una regla, cámbiala solo en su fichero: no la copies aquí. Si cambias el `paths:` de una regla, actualiza su fila en esta tabla.
