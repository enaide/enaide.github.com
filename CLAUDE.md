# CLAUDE.md

Este archivo orienta a Claude Code (claude.ai/code) cuando trabaja con el código de este repositorio.

## Qué es

CV web personal (ingeniero DevOps) servido tal cual desde la raíz de `main` por GitHub Pages (`.nojekyll`). HTML + CSS + JS *vanilla*: sin framework, sin *build step*, sin `package.json`, sin peticiones a terceros en *runtime* (fuentes *self-hosted*). Contenido, documentación y commits en **español**. Antes de cualquier cambio visual, lee `README.md` (concepto «Infraestructura visible», tokens y contraste, decisiones descartadas).

## Comandos

```bash
python3 -m http.server 8000      # vista previa en http://localhost:8000/
npx html-validate index.html     # debe dar 0 errores
python3 scripts/generate-cv.py   # cv.md → cv.pdf (requiere Chrome/Chromium; --chrome RUTA)
./scripts/stamp.sh               # fecha UTC de hoy en el <time> del pie y en <lastmod> de sitemap.xml; antes de cada commit
```

Sin tests ni CI: GitHub Actions se descartó a propósito y el sitio no debe mencionarlo. La verificación es manual (html-validate, Lighthouse, capturas con Playwright de 320 a 1280 px) y se registra en `VERIFICACION.md` en secciones numeradas y fechadas.

## Contenido: una fuente, copias sincronizadas a mano

`cv.md` es la fuente de verdad; nada se genera desde él en *runtime*. Cada cambio se replica en:

1. `index.html`: secciones `#perfil`, `#experiencia`, `#proyectos-ia`, `#proyectos`, `#competencias`, `#formacion` y el `<footer id="contacto">`. El contenido vive en el HTML (legible sin JS por rastreadores y agentes); nunca lo muevas a JS.
2. `<head>` de `index.html`: `meta description`, etiquetas `og:*`/`twitter:*` y JSON-LD (`Person`), que repiten datos de resumen (cargo, nº de repositorios).
3. `llms.txt`: resumen para agentes (perfil, experiencia reciente, proyectos destacados).
4. `cv.pdf`: regenerar con `scripts/generate-cv.py`, cuyo conversor solo admite el Markdown que usa `cv.md` (encabezados, listas, enlaces, `code`, **negrita**). Si añades sintaxis, amplía `inline_markdown`/`markdown_to_html`.

Otras duplicaciones manuales:

- **Diagrama del clúster:** las fuentes `assets/img/diagrama-ancho.svg` (≥ 640 px) y `diagrama-vertical.svg` (< 640 px) se pegan inline, sin `xmlns`, en `<figure class="hero__figure">` (que también contiene la foto `foto.webp`/`foto.png`). La animación Pending→Ready es CSS puro y solo se activa con `prefers-reduced-motion: no-preference`.
- **Iconos:** *sprite* de `<symbol id="i-…">` al inicio de `<body>`, copiados literalmente de los SVG *original* de Devicon en `assets/img/icons/`, con `id` internos únicos. Los rellenos negros u oscuros de marca pasan a `style="fill:var(--icon-reverse,#xxx)"` y los blancos interiores a `var(--icon-paper,#fff)`, para que el tema oscuro muestre la variante inversa oficial. Solo iconos de tecnologías con licencia; nunca redibujados.
- **Enlaces de «Documentación del proyecto»:** anclas reales del README de cada repositorio (*slug* de GitHub: minúsculas, se conservan los acentos, espacios → guiones). Si la sección no existe, elimina el enlace; no inventes anclas.

## Frontend

- `assets/css/styles.css` va por secciones numeradas: tokens, fuentes y base, layout, componentes, hero y diagrama, pie, movimiento, print. Los dos temas comparten nombres de token (`--bg`, `--surface`, `--text`, `--muted`, `--accent`, `--ready`, `--link`…). El oscuro es el predeterminado; el claro se activa con `prefers-color-scheme` o con `data-theme="light"` en `<html>`. Un color nuevo debe cumplir 4,5:1 en texto y 3:1 en UI (tabla del README).
- Breakpoints 480 · 640 · 768 · 1024; `--container` 1160 px; espaciado en escala de 4 px; duraciones `--t-fast` 150 ms y `--t-base` 250 ms, nunca > 300 ms.
- `assets/js/main.js` solo gestiona el *toggle* de tema (en `localStorage` dentro de `try/catch`) y el menú móvil. Sin JS, el sitio debe leerse y navegarse completo.
- html-validate: no pongas `aria-label` en `ul.chips` ni en `ol.timeline` (`aria-label-misuse`).

## Git

- `preview-v1.html` y `progress.md` (sin seguimiento) son de un rediseño visual **rechazado**: no los incluyas en commits ni los publiques. Añade los archivos de forma explícita, nunca con `git add -A`.
- Mensajes de commit en español, empezando por un verbo en presente (p. ej. «elimina aria-label de…», «Actualiza perfil…»).
