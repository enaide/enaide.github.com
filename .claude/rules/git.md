# Git

## Mensajes de commit

- Asunto en español, con mayúscula inicial y un verbo en presente de indicativo: «Actualiza perfil…», «Elimina aria-label de…», «Corrige…».
- Unos 50 caracteres, nunca más de 72, sin punto final y sin prefijos en inglés («add», «update»).
- Si hace falta, deja una línea en blanco y explica el porqué en el cuerpo.

## Antes de hacer commit

- Sigue el orden de `comandos.md`: PDF si cambió `cv.md`, `stamp.sh`, validación de `index.html` (`validacion.md`) y `VERIFICACION.md`.
- Revisa `git status`. README §5 usa `git add -A`, que mete todo lo que no ignora `.gitignore` (hoy solo ignora `.idea`); comprueba que no entra nada temporal, como `scripts/__pycache__/`.

## Publicar

- GitHub Pages despliega desde `main` / raíz (README §5): **un push a `main` publica el sitio**. No hagas push sin la confirmación del usuario.
- Después de publicar, comprueba `https://enaide.github.io/`, `/cv.md`, `/cv.pdf` y `/sitemap.xml`.
