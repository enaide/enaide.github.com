---
paths:
  - "assets/css/**"
---

# Estilo de código: CSS (`assets/css/styles.css`)

Reglas deducidas del código actual; la sangría y el idioma de los comentarios están en `CLAUDE.md`. Si una regla y el código discrepan, sigue al código existente y avisa al usuario de la discrepancia en tu respuesta.

- Clases en BEM ligero: `bloque__elemento--modificador` (`hero__figure`, `btn--ghost`, `diagram--wide`).
- Sin `!important` (lo declara la cabecera del fichero) y sin selectores por id (hoy no hay ninguno).
- Colores y duraciones siempre mediante tokens (`var(--…)`). Fuera de la sección 1, los hexadecimales solo aparecen en dos sitios: la paleta de `@media print`, que redefine tokens, y `fill: #000` de `.icon` (sección 2).
- Espaciado con `--s-*` y tamaños de letra de la interfaz con `--fs-*`. Excepciones que ya existen:
  - `em` relativos para `code` y los enlaces impresos.
  - px en el texto del diagrama (`.dg-t*`), porque el SVG escala con su `viewBox`.
  - `pt` en `@media print`.
  - px en bordes y detalles (`1px`, `2px`…) y en las *media queries*, donde `var()` no funciona.
- Hexadecimales de los tokens en mayúsculas (`#0B1220`). Excepción actual: la paleta de `@media print` está en minúsculas.
