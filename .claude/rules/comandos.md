# Comandos

```bash
python3 -m http.server 8000      # vista previa en http://localhost:8000/
python3 scripts/generate-cv.py   # cv.md → cv.pdf (requiere Chrome/Chromium; --chrome RUTA)
./scripts/stamp.sh               # fecha UTC de hoy en el <time> del pie y en <lastmod> de sitemap.xml
```

La validación de `index.html` con html-validate (en Podman, sin Node.js) se describe en `validacion.md`.

## Orden antes de un commit

Los pasos, siempre en este orden:

1. Regenera `cv.pdf` con `python3 scripts/generate-cv.py`.
2. `./scripts/stamp.sh`.
3. Valida `index.html` según `validacion.md`.
4. Anota la verificación en `VERIFICACION.md` (formato abajo).

Qué pasos lleva el commit según los ficheros que cambia. Si cambia ficheros de varias filas, haz todos los pasos que marque cualquiera de ellas.

| Si el commit cambia… | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| `cv.md` | Sí | Sí | Sí | Sí |
| Código de `scripts/` (no solo comentarios) | No | Sí | Sí | Sí |
| `.claude/rules/validacion.compose.yaml` | No | No | Sí | Sí |
| Solo documentación interna (`README.md`, `VERIFICACION.md`, `.gitignore`, el resto de `.claude/`) o solo comentarios de `scripts/` | No | No | No | Sí |
| Cualquier otro fichero (`index.html`, `assets/`, `llms.txt`, `sitemap.xml`…) | No | Sí | Sí | Sí |

La fecha del pie y de `sitemap.xml` anuncia cambios del sitio: por eso la documentación interna y el YAML de validación no ejecutan `stamp.sh`.

### Formato de `VERIFICACION.md` (paso 4)

- Añade al final, tras una línea `---`, una sección `## N. Sesión DD/MM/AAAA — tema`, con N = número de la última sección + 1, y subsecciones `### N.1`, `### N.2`…
- Como en las secciones existentes, copia los comandos ejecutados y su resultado en bloques ` ```text `.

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
