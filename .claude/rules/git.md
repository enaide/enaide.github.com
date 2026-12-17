# Git

## Mensajes de commit

- Asunto en español, con mayúscula inicial y un verbo en presente de indicativo: «Actualiza perfil…», «Elimina aria-label de…», «Corrige…».
- Unos 50 caracteres, nunca más de 72, sin punto final y sin prefijos en inglés («add», «update»).
- Si hace falta, deja una línea en blanco y explica el porqué en el cuerpo.

## Antes de hacer commit

- Sigue «Orden antes de un commit» de `comandos.md`.
- Revisa `git status` y añade los ficheros por su ruta (`git add RUTA…`). Nunca uses `git add -A`, `git add .` ni `git add --all`: entraría cualquier fichero temporal que `.gitignore` no cubra.

## Publicar

- GitHub Pages despliega desde `main` / raíz (README §5): **un push a `main` publica el sitio**. No hagas push sin la confirmación explícita del usuario en su último mensaje: una confirmación anterior no vale para otro push.
- Después de publicar, comprueba que `https://enaide.github.io/`, `/cv.md`, `/cv.pdf` y `/sitemap.xml` responden HTTP 200 y que cada uno es idéntico byte a byte a su fichero local (`index.html`, `cv.md`, `cv.pdf`, `sitemap.xml`), como en VERIFICACION §12.1.
