---
paths:
  - "cv.md"
  - "index.html"
  - "llms.txt"
---

# Contenido: una fuente, copias sincronizadas a mano

`cv.md` es la fuente de verdad; nada se genera desde él en *runtime*. Cambia primero `cv.md` y después replica el cambio, en este orden:

| # | Dónde | Qué hay que revisar |
| --- | --- | --- |
| 1 | `index.html`, cuerpo | El hero `#top` (cargo, línea de resumen con el nº de repositorios, contacto); `#perfil`, `#experiencia`, `#proyectos-ia`, `#proyectos`, `#competencias`, `#formacion`; el `<footer id="contacto">`. Las tecnologías de cada proyecto son `<li>` de `<ul class="chips">` |
| 2 | `index.html`, `<head>` | `<title>`, `meta description`, `og:*`/`twitter:*` y el JSON-LD `Person` (`jobTitle`, `description`, `email`, `telephone`, `address`, `sameAs`, `knowsLanguage`, `knowsAbout`, `alumniOf`) |
| 3 | `llms.txt` | Perfil, experiencia reciente y proyectos destacados |
| 4 | `cv.pdf` | Regenéralo con `python3 scripts/generate-cv.py`; el Markdown que admite está en `cv-markdown.md` |

- El contenido vive en el HTML, legible sin JS por rastreadores y agentes; nunca lo muevas a JS.
- El nº de repositorios de IA aparece en cifra («7 repositorios») en varias líneas de `index.html` y `cv.md`, y en letra («Siete repositorios») en `llms.txt`. Antes de cambiarlo, localiza las dos formas con:

  ```bash
  grep -noE '[0-9]+ repositorios|[A-Za-zÁÉÍÓÚáéíóúñ]+ repositorios' index.html cv.md llms.txt
  ```

## Enlaces de «Documentación del proyecto»

Son anclas reales del README de cada repositorio (*slug* de GitHub: minúsculas, se conservan los acentos, espacios → guiones). Si la sección no existe, elimina el enlace; no inventes anclas.

## Excepciones deliberadas

- **Permiso de trabajo:** `cv.md` (y por tanto `cv.pdf`) dice «A Coruña, Galicia (España) · Residencia y permiso de trabajo vigentes». El hero, el pie de `index.html` y `llms.txt` solo dicen «A Coruña, Galicia (España)»: el permiso de trabajo no se muestra en la página por decisión del usuario. No lo añadas al sincronizar.
