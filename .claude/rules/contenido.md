# Contenido: una fuente, copias sincronizadas a mano

`cv.md` es la fuente de verdad; nada se genera desde él en *runtime*. Cambia primero `cv.md` y después replica el cambio, en este orden:

| # | Dónde | Qué hay que revisar |
| --- | --- | --- |
| 1 | `index.html`, cuerpo | El hero `#top` (cargo, línea de resumen con el nº de repositorios, contacto); `#perfil`, `#experiencia`, `#proyectos-ia`, `#proyectos`, `#competencias`, `#formacion`; el `<footer id="contacto">`. Las tecnologías de cada proyecto son `<li>` de `<ul class="chips">` |
| 2 | `index.html`, `<head>` | `<title>`, `meta description`, `og:*`/`twitter:*` y el JSON-LD `Person` (`jobTitle`, `description`, `email`, `telephone`, `address`, `sameAs`, `knowsLanguage`, `knowsAbout`, `alumniOf`) |
| 3 | `llms.txt` | Perfil, experiencia reciente y proyectos destacados |
| 4 | `cv.pdf` | Regenéralo con `python3 scripts/generate-cv.py` |

- El contenido vive en el HTML, legible sin JS por rastreadores y agentes; nunca lo muevas a JS.
- El nº de repositorios de IA aparece en cifra («7 repositorios») en varias líneas de `index.html` y `cv.md`, y en letra («Siete repositorios») en `llms.txt`. Busca las dos formas antes de cambiarlo.

## Markdown que admite el conversor del PDF

`inline_markdown`/`markdown_to_html` de `scripts/generate-cv.py` solo admiten:

- Encabezados `#`, `##` y `###`, y separadores `---`.
- Listas de un nivel con guion inicial; las sangrías se pierden.
- Enlaces `[texto](http…)`; no `mailto:` ni rutas relativas.
- `` `code` `` y `**negrita**`.

Cada línea no vacía es un párrafo. La cursiva, las listas numeradas, las citas `>` y `####` salen como texto literal. Una lista solo se cierra con una línea en blanco, un encabezado o `---`: deja siempre una línea en blanco tras una lista, o el párrafo siguiente quedará dentro del `<ul>`. Si necesitas otra sintaxis en `cv.md`, amplía antes el conversor.

## Otras duplicaciones manuales

- **Diagrama del clúster:** las fuentes `assets/img/diagrama-ancho.svg` (≥ 640 px) y `diagrama-vertical.svg` (< 640 px) se pegan inline, sin `xmlns`, en `<figure class="hero__figure">`. La foto (`<picture>` con `foto.webp`/`foto.png`) **no** está en esa figure, sino en `.hero__text`. Tras editar el diagrama, comprueba que la fuente y la copia inline coinciden:

  ```bash
  diff <(sed 's/ xmlns="[^"]*"//; s/^ *//' assets/img/diagrama-ancho.svg) \
       <(awk '/<svg class="diagram diagram--wide"/,/<\/svg>/' index.html | sed 's/^ *//')
  # igual con diagrama-vertical.svg y diagram--tall; ambos deben salir vacíos
  ```

- **Iconos:** *sprite* de `<symbol id="i-…">` al inicio de `<body>`, copiados literalmente de los SVG *original* de Devicon en `assets/img/icons/`, con `id` internos únicos. Los rellenos negros u oscuros de marca pasan a `style="fill:var(--icon-reverse,#xxx)"` y los blancos interiores a `var(--icon-paper,#fff)`, para que el tema oscuro muestre la variante inversa oficial. Solo iconos de tecnologías con licencia; nunca redibujados.
- **Enlaces de «Documentación del proyecto»:** anclas reales del README de cada repositorio (*slug* de GitHub: minúsculas, se conservan los acentos, espacios → guiones). Si la sección no existe, elimina el enlace; no inventes anclas.

## Excepciones deliberadas

- **Permiso de trabajo:** `cv.md` (y por tanto `cv.pdf`) dice «A Coruña, Galicia (España) · Residencia y permiso de trabajo vigentes». El hero, el pie de `index.html` y `llms.txt` solo dicen «A Coruña, Galicia (España)»: el permiso de trabajo no se muestra en la página por decisión del usuario. No lo añadas al sincronizar.
