# Comandos

```bash
python3 -m http.server 8000      # vista previa en http://localhost:8000/
python3 scripts/generate-cv.py   # cv.md → cv.pdf (requiere Chrome/Chromium; --chrome RUTA)
./scripts/stamp.sh               # fecha UTC de hoy en el <time> del pie y en <lastmod> de sitemap.xml
```

La validación de `index.html` con html-validate (en Podman, sin Node.js) se describe en `validacion.md`.

## Orden antes de un commit

1. Si cambió `cv.md`, regenera `cv.pdf`.
2. `./scripts/stamp.sh`.
3. Valida `index.html` según `validacion.md`.
4. Anota la verificación en `VERIFICACION.md` (secciones numeradas y fechadas).

Si el commit solo cambia documentación interna (`README.md`, `VERIFICACION.md`, `.gitignore`, `.claude/`) o comentarios de `scripts/`, omite los pasos 2 y 3: la fecha del pie y de `sitemap.xml` anuncia cambios del sitio.

## Lo que conviene saber de cada uno

- **`stamp.sh`**
  - No se limita al pie: en cada línea de `index.html` sustituye el primer `<time datetime="AAAA-MM-DD">AAAA-MM-DD</time>` que encuentre (el `sed` no lleva `g`). No añadas otro `<time>` con ese formato exacto.
  - Pone la misma fecha en los tres `<lastmod>` de `sitemap.xml` (`/`, `cv.md` y `cv.pdf`), aunque alguno no haya cambiado.
- **`generate-cv.py`**
  - Busca `google-chrome`, `google-chrome-stable`, `chromium` y `chromium-browser`, por ese orden.
  - Si está `pdfinfo`, muestra también el nº de páginas.
  - Sustituye `cv.pdf` de forma atómica y solo si Chrome produjo un PDF válido.
  - Para importarlo en pruebas, usa `python3 -B`, que no crea `scripts/__pycache__/`.

## Sin tests ni CI

GitHub Actions se descartó a propósito y el sitio no debe mencionarlo. La verificación es manual: html-validate, Lighthouse y capturas con Playwright de 320 a 1280 px.
