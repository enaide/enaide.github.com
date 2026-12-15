# Verificación — Fase 3 (13/11/2026, revisada tras el cambio a iconos a color)

Entorno: Chromium headless (Playwright) sobre `python3 -m http.server`, sin caché, sin red externa. Herramientas: `html-validate` 10.x, Lighthouse 13.x.

## 1. HTML

```
$ npx html-validate index.html
(sin errores ni avisos)
```
Correcciones aplicadas durante la verificación: `DOCTYPE` en mayúsculas, `<title>` reducido a 68 caracteres, espacios no separables en el teléfono.

Actualización 15/12/2026: la v2.3 (14/12) reintrodujo 9 errores `aria-label-misuse` al replicar el patrón de chips en las 4 tarjetas de IA. Se resolvieron eliminando el `aria-label` de los `ul.chips` y del `ol.timeline`. Validación actual: **0 errores** (detalle en §10.1).

## 2. Lighthouse

| Preset | Performance | Accesibilidad | Buenas prácticas | SEO | FCP | LCP | CLS | TBT |
|---|---|---|---|---|---|---|---|---|
| Móvil (Moto G Power, 4G lento) | **100** | **100** | **100** | **100** | 1,2 s | 1,2 s | 0 | 50 ms |
| Escritorio | **100** | **100** | **100** | **100** | 0,4 s | 0,4 s | 0 | 0 ms |

Informes completos: `lh-mobile.json` y `lh-desktop.json` (fuera del repo, en el paquete de entrega).

## 3. Peso de la página de inicio

| Fichero | Bytes |
|---|---|
| `index.html` (incluye sprite de 18 iconos a color, monograma y 2 diagramas SVG) | 102 000 |
| `assets/fonts/inter-latin-wght.woff2` | 48 256 |
| `assets/fonts/jetbrains-mono-latin-wght.woff2` | 40 404 |
| `assets/css/styles.css` | 20 906 |
| `assets/js/main.js` | 1 887 |
| **Total transferido en la home** | **≈ 208 KB** (presupuesto: < 400 KB) |

Sin peticiones a terceros. `og.png` (59 KB) solo lo descargan las redes sociales.

## 4. Responsive y layout

| Ancho | Resultado |
|---|---|
| 320 px | `scrollWidth == innerWidth` (sin scroll horizontal). Diagrama en variante vertical. Botones a ancho completo. |
| 360 px | Menú móvil: abre con el botón, cierra con `Esc` (foco vuelve al botón), al pulsar un enlace o fuera. |
| 640 px (equivale a zoom 200 % en 1280) | Sin scroll horizontal; una columna. |
| 768 px | Sin scroll horizontal tras ocultar el nombre de la marca en la nav (768–1023 px). Diagrama ancho. Competencias a 2 columnas. |
| 1024 px | Hero 5/7 columnas, tarjetas 2 columnas, competencias 3 columnas. |
| 1280 px | Capturas finales en ambos temas. |

## 5. Accesibilidad

- Orden de tabulación: `Ir al contenido` → marca → Perfil → Proyectos → Competencias → Experiencia → … (comprobado con `Tab`).
- Anillo de foco visible (2 px ámbar + offset) en todos los elementos interactivos; *skip-link* aparece al recibir foco.
- `prefers-reduced-motion: reduce`: etiquetas `Pending` con `opacity: 0` y `animation: none` desde el primer frame; nodos en `Ready`.
- Jerarquía de encabezados: `h1 · h2 h2 h3×4 · h2 · h2 h3×3 · h2 · h2`, sin saltos.
- Landmarks: `header`, `nav[aria-label]`, `main`, `section[aria-labelledby]`, `footer`.
- Diagramas: `role="img"` con `<title>` y `<desc>`; cada nodo en `<g role="group" aria-label>`. Iconos decorativos con `aria-hidden`.
- Botón de tema: `aria-label` dinámico ("Cambiar a tema claro/oscuro"); preferencia persistida y respetada tras recargar.
- Contraste: todos los tokens de texto ≥ 5,1:1 en claro y ≥ 7,7:1 en oscuro (tabla en README §2).
- Iconos de marca a color: comprobados visualmente en ambos temas; en oscuro, Ansible, GitHub, Helm, AWS y Red Hat usan su variante inversa oficial. Son decorativos (`aria-hidden`) y siempre van acompañados del nombre en texto.
- Sin JavaScript: navegación visible, `<details>` nativos, diagrama en `Ready`, tema según sistema; el botón de tema se oculta.

## 6. SEO y datos estructurados

- `<title>` 68 caracteres, `meta description`, `canonical`, Open Graph (`og.png` 1200×630 generada), Twitter Card, `theme-color` por tema, `manifest`, favicons SVG/PNG.
- JSON-LD `Person` válido (parsea; `knowsAbout` 64 entradas tomadas del CV; `sameAs` GitHub, Docker Hub, LinkedIn). No se ha ejecutado el validador de Google (sin acceso de red desde el entorno); pendiente de pasar en <https://validator.schema.org/> tras publicar.
- `sitemap.xml`, `robots.txt`, `llms.txt`, `/cv.md` y `/cv.pdf` enlazados desde el pie.

## 7. Contenido

- 45 anclas internas; 0 rotas.
- `cv.md` contiene desde el 13/12/2026 la versión optimizada del CV (cuatro etapas 2007–2026); antes era copia byte a byte de `cv-devops.md` v2.
- 9 placeholders `{{ANCLA_*}}` con la marca "ancla pendiente": resueltos el 13/12/2026 con los anclajes reales de los README de los tres repos; listado en README §8.
- Ningún texto fuera del CV salvo microcopy de interfaz: "Ir al contenido", "Menú", "Ver proyectos", "Descargar CV (PDF)", "GitHub", "Documentación del proyecto", "Ver repositorio →", "Servicio →", "Chart de Helm →", "Cambiar a tema claro/oscuro", etiquetas de la línea de tiempo (derivadas del párrafo del perfil) y la barra de estado.

## 8. Impresión

`@media print`: nav, botones, paneles y barra de estado ocultos; diagrama ancho estático; URLs externas impresas entre paréntesis. 12 páginas A4 en medición headless del 13/12/2026 (@page A4, márgenes 1,4 cm, `<details>` plegados), tras la actualización de contenido.

## 9. Pendiente (no verificable desde este entorno)

- Validación de JSON-LD y OG en herramientas externas tras publicar.

Resuelto el 13/12/2026: existencia de `terraform-k8s-cluster`, `helm-api-config-store`, `podman-micro-services` y `ansible-wordpress` verificada vía API de GitHub; el renombrado previsto en la decisión D4 se descartó (el repositorio permanece como `ansible-wordpress`, y el sitio y el CV ya lo usan con ese nombre).

## 10. Sesión 15/12/2026 — ajustes de IA aplicada y seguridad

### 10.1 Corrección de accesibilidad (`aria-label-misuse`)

- Detectados 9 errores `aria-label-misuse` de `html-validate` (8 `<ul class="chips">` + 1 `<ol class="timeline">`). Origen: el patrón ya existía en la v2.0 (13/11) y la v2.3 (14/12) lo replicó al añadir las 4 tarjetas de IA (de 5 a 9 instancias).
- Resolución (enfoque A, sin alterar el DOM): eliminado el `aria-label` de las listas. Validación actual: **0 errores** (`exit code 0`).

### 10.2 Contenido: entrada `docling-lab` renombrada

- Título de la tarjeta y del CV cambiado a **"Ingesta documental para RAG con FastAPI, Celery y Docling"** (antes "Pipeline documental asíncrono…").
- Eliminada la referencia a `n8n-lab` del CV y del sitio; añadido el encuadre RAG (prefijo `search_document`, base de datos vectorial). Actualizados `cv.md`, `index.html`, `llms.txt` y `cv.pdf` (5 páginas).

### 10.3 Repositorio `docling-lab` (externo)

- Historia git reescrita: 22 commits → 13 (eliminadas las referencias a n8n-lab y a su banco de pruebas; mensajes de commit saneados). Publicada con `--force-with-lease`; remoto en sincronía.
- `pyproject.toml` y `uv.lock` ahora declaran las dependencias reales del servicio (fastapi, celery, redis, docling, torch, transformers…); README actualizado a `uv sync`.
- Backup local de la historia original: rama `backup-antes-reescritura` (no publicada).

### 10.4 Seguridad

- Claves de la fase RAG (Voyage, Anthropic, Cohere) sustituidas por el patrón `XXX-YY-AACC` en `.env` y en el backup del notebook. Verificado: cero valores reales en disco y cero en historial git.

### 10.5 Pendiente (opcional, fuera del alcance del CV)

- Revocar/rotar las claves viejas en las consolas de Anthropic, Voyage AI y Cohere (aunque ya no estén en disco).
- Revisar secretos en claro en la infra n8n de `cloud resorts/` (n8n-stack, fwhisper, qdrant, ollama) y el `SUPABASE_KEY` de `api-supabase`.
- Detalle menor en `docling-lab`: `EmbeddingService` carga `bert-base-uncased` como tokenizador en lugar del de `nomic-embed-text-v1.5`.
