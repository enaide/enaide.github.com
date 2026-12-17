---
paths:
  - "cv.md"
  - "scripts/generate-cv.py"
---

# Markdown que admite el conversor del PDF

`inline_markdown`/`markdown_to_html` de `scripts/generate-cv.py` solo admiten:

- Encabezados `#`, `##` y `###`, y separadores `---`.
- Listas de un nivel con guion inicial; las sangrías se pierden.
- Enlaces `[texto](http…)`; no `mailto:` ni rutas relativas.
- `` `code` `` y `**negrita**`.

Cada línea no vacía es un párrafo. La cursiva, las listas numeradas, las citas `>` y `####` salen como texto literal. Una lista solo se cierra con una línea en blanco, un encabezado o `---`: deja siempre una línea en blanco tras una lista, o el párrafo siguiente quedará dentro del `<ul>`. Si necesitas otra sintaxis en `cv.md`, amplía antes el conversor.
