---
paths:
  - "index.html"
  - "assets/css/**"
  - "assets/js/**"
  - "assets/img/**"
---

# Frontend

## CSS

- `assets/css/styles.css` va por secciones numeradas: 1 tokens, 2 fuentes y base, 3 layout, 4 componentes, 5 hero y diagrama, 7 pie, 8 movimiento, 9 print. **No hay sección 6**; no la crees ni renumeres sin motivo. Si añades o renombras una sección, actualiza también el comentario de cabecera del fichero.
- Breakpoints 480 · 640 · 768 · 1024; `--container` 1160 px; espaciado en escala de 4 px (`--s-1` … `--s-24`); duraciones `--t-fast` 150 ms y `--t-base` 250 ms, nunca > 300 ms.

## Temas y color

- Los dos temas comparten nombres de token (`--bg`, `--surface`, `--text`, `--muted`, `--accent`, `--ready`, `--link`…).
- El oscuro es el predeterminado. El claro se activa con `prefers-color-scheme: light` o con `data-theme="light"` en `<html>`; `data-theme="dark"` manda sobre la preferencia del sistema.
- `@media print` redefine su propia paleta: un token de color nuevo necesita valor en oscuro, en claro y en print.
- Contraste mínimo: 4,5:1 en texto y 3:1 en UI (tabla del README).
- `--icon-reverse` y `--icon-paper` solo tienen valor en el tema oscuro; en el claro y en print valen `initial`, así que se usa el color de respaldo de `var()`.

## JavaScript

- **Script inline del `<head>`:** cambia la clase `no-js` por `js` en `<html>` y aplica el tema guardado en `localStorage` antes del primer pintado.
  - El CSS depende de `.js`/`.no-js`. Sin la clase `js`, el botón de tema se oculta, el menú móvil pasa a ser una lista que salta de línea y el diagrama aparece directamente en Ready, sin animación; además, se ignora el tema guardado.
  - No lo borres, no lo muevas a `main.js` ni a otro fichero y no le pongas `type="module"`: se ejecutaría después del primer pintado.
- **`assets/js/main.js`** (módulo, al final de `<body>`): solo gestiona el *toggle* de tema (escribe en `localStorage` dentro de `try/catch`) y el menú móvil.
- Todo acceso a `localStorage`, en el script inline o en `main.js`, va dentro de `try/catch`.
- Sin JS, el sitio debe leerse y navegarse completo.
- La animación Pending→Ready del diagrama es CSS puro y solo se activa con `prefers-reduced-motion: no-preference`.

## Diagrama del clúster

Las fuentes `assets/img/diagrama-ancho.svg` (≥ 640 px) y `diagrama-vertical.svg` (< 640 px) se pegan inline, sin `xmlns`, en `<figure class="hero__figure">`. La foto (`<picture>` con `foto.webp`/`foto.png`) **no** está en esa figure, sino en `.hero__text`. Tras editar el diagrama, comprueba que cada fuente y su copia inline coinciden. Los dos comandos deben salir vacíos:

```bash
diff <(sed 's/ xmlns="[^"]*"//; s/^ *//' assets/img/diagrama-ancho.svg) \
     <(awk '/<svg class="diagram diagram--wide"/,/<\/svg>/' index.html | sed 's/^ *//')
diff <(sed 's/ xmlns="[^"]*"//; s/^ *//' assets/img/diagrama-vertical.svg) \
     <(awk '/<svg class="diagram diagram--tall"/,/<\/svg>/' index.html | sed 's/^ *//')
```

## Iconos

*Sprite* de `<symbol id="i-…">` al inicio de `<body>`, copiados literalmente de los SVG *original* de Devicon en `assets/img/icons/`, con `id` internos únicos. Los rellenos negros u oscuros de marca pasan a `style="fill:var(--icon-reverse,#xxx)"` y los blancos interiores a `var(--icon-paper,#fff)`, para que el tema oscuro muestre la variante inversa oficial. Solo iconos de tecnologías con licencia; nunca redibujados. Los ficheros de `assets/img/icons/` son de terceros: no los reformatees.

## Validación

- html-validate: no pongas `aria-label` en `ul.chips` ni en `ol.timeline` (`aria-label-misuse`).
