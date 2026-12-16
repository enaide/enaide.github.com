---
paths:
  - "index.html"
  - "assets/**/*.css"
  - "assets/**/*.js"
  - "assets/**/*.svg"
  - "scripts/**"
---

# Directrices de estilo de código

Reglas deducidas del código actual. Si una regla y el código discrepan, sigue al código existente y avisa de la discrepancia.

## General

- Sangría de 2 espacios en HTML, CSS y JS; de 4 en Python (PEP 8). Sin tabuladores.
- Comentarios, docstrings y mensajes de error en español.

## HTML (`index.html`)

- Elementos vacíos sin barra final: `<meta …>`, `<link …>`, `<img …>`, `<source …>`. El SVG inline sí usa `/>`.
- Cada sección del `<main>` y el pie van precedidos de un comentario `<!-- ============ NOMBRE ============ -->`.
- Enlaces externos con `rel="noopener"` (`rel="me noopener"` en los perfiles propios) y sin `target`.
- Iconos decorativos ocultos a lectores de pantalla: `aria-hidden="true"` en el `<svg>` o en su contenedor (p. ej. `span.card__icons`).

## CSS (`assets/css/styles.css`)

- Clases en BEM ligero: `bloque__elemento--modificador` (`hero__figure`, `btn--ghost`, `diagram--wide`).
- Sin `!important` (lo declara la cabecera del fichero) y sin selectores por id (hoy no hay ninguno).
- Colores y duraciones siempre mediante tokens (`var(--…)`). Fuera de la sección 1 solo aparecen hexadecimales en la paleta de `@media print`, que redefine tokens.
- Espaciado con `--s-*` y tamaños de letra de la interfaz con `--fs-*`. Excepciones que ya existen:
  - `em` relativos para `code` y los enlaces impresos.
  - px en el texto del diagrama (`.dg-t*`), porque el SVG escala con su `viewBox`.
  - `pt` en `@media print`.
  - px en bordes y detalles (`1px`, `2px`…) y en las *media queries*, donde `var()` no funciona.
- Hexadecimales de los tokens en mayúsculas (`#0B1220`). Excepción actual: la paleta de `@media print` está en minúsculas.

## JavaScript

- `assets/js/main.js`: módulo ES, `const`/`let` (nunca `var`), comillas simples, punto y coma, y comprobación de que el elemento existe antes de usarlo (`if (!toggle) return`).
- Script inline del `<head>`: escrito en ES5 (`var`, función autoejecutable). Mantén ese estilo si lo tocas.
- Todo acceso a `localStorage` va dentro de `try/catch`.

## Python (`scripts/generate-cv.py`)

- Solo la biblioteca estándar: no añadas dependencias.
- `from __future__ import annotations`, anotaciones de tipo en todas las funciones, `pathlib.Path` y rutas relativas a `ROOT` (la raíz del repositorio).
- Los errores esperados se lanzan como `RuntimeError`; `main()` los captura, los imprime en `stderr` con el prefijo `Error:` y devuelve el código de salida.

## Bash (`scripts/*.sh`)

- `#!/usr/bin/env bash`, `set -euo pipefail` y `cd "$(dirname "$0")/.."` para trabajar desde la raíz.
- Comentario inicial con qué hace el script y cómo se usa.
- `sed -i -E` sin sufijo es sintaxis de GNU sed (Linux); en macOS fallaría.
