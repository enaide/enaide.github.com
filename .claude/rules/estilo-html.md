---
paths:
  - "index.html"
---

# Estilo de código: HTML (`index.html`)

Reglas deducidas del código actual; la sangría y el idioma de los comentarios están en `CLAUDE.md`. Si una regla y el código discrepan, sigue al código existente y avisa al usuario de la discrepancia en tu respuesta.

- Elementos vacíos sin barra final: `<meta …>`, `<link …>`, `<img …>`, `<source …>`. El SVG inline sí usa `/>`.
- Cada sección del `<main>` y el pie van precedidos de un comentario `<!-- ============ NOMBRE ============ -->`.
- Enlaces externos con `rel="noopener"` (`rel="me noopener"` en los perfiles propios) y sin `target`.
- Iconos decorativos ocultos a lectores de pantalla: `aria-hidden="true"` en el `<svg>` o en su contenedor (p. ej. `span.card__icons`).
- Script inline del `<head>`: escrito en ES5 (`var`, función autoejecutable). Mantén ese estilo si lo tocas.
