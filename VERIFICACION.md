# Verificación — Fase 3 (13/11/2026, revisada tras el cambio a iconos a color)

Entorno: Chromium headless (Playwright) sobre `python3 -m http.server`, sin caché, sin red externa. Herramientas: `html-validate` 10.x, Lighthouse 13.x.

> **Estado más reciente:** la verificación local está en §11 y la comprobación pública posterior al despliegue en §12. Las cifras de las secciones anteriores se conservan como historial de sus respectivas sesiones.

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

---

## 11. Sesión 15/12/2026 — actualización senior, IA aplicada y PDF reproducible

Esta sección documenta el estado posterior a la revisión de Cognidatum, la ampliación de los proyectos de IA y la reorganización del sitio. Sustituye como referencia actual a los valores de navegación, contenido y PDF descritos en secciones anteriores.

### 11.1 Contenido y estructura

- Titular actualizado a **Ingeniero DevOps Senior · Terraform · Ansible · Kubernetes · AWS · IA aplicada**.
- Trayectoria diferenciada sin atribuir 19 años a DevOps: TI desde 2007, administración de infraestructura desde 2009, AWS en puestos de desarrollo entre 2018 y 2023 y administración integral cloud en 2025–2026.
- Cognidatum actualizado como proyecto personal, con 21 servicios acumulados correspondientes a 14 plataformas y componentes en 1 VPS de Contabo.
- Los 7 repositorios públicos de IA están enlazados en `cv.md`, `index.html` y `llms.txt`; `api-gpu-whisper` tiene tarjeta propia en el sitio.
- Getronics conserva los mismos hechos profesionales. Datacimex utiliza las fechas `02/2018 – 06/2018`; Salud y Desoft tienen artículos propios en el sitio.
- Orden actual: **Perfil → Experiencia → IA aplicada → Proyectos técnicos → Competencias → Formación**.
- Navegación actualizada en el mismo orden y botón principal dirigido a `#proyectos-ia`.
- Eliminado `worksFor: Cognidatum` del JSON-LD para no presentar el proyecto personal como empleo actual.

### 11.2 HTML, DOM y datos estructurados

Comandos y comprobaciones ejecutados:

```text
$ npx --yes html-validate@10 index.html
(exit code 0; sin errores ni avisos)
```

- 65 identificadores; 0 duplicados.
- 51 enlaces internos, con 28 destinos únicos; 0 anclas internas sin destino.
- JSON-LD `Person`: 1 bloque válido al analizarlo como JSON; 73 entradas en `knowsAbout`.
- `<title>` actual: 65 caracteres.
- `index.html`: 115 383 bytes tras los cambios de contenido.
- `git diff --check`: sin errores.

### 11.3 Lighthouse actual

Ejecución con Lighthouse 13.8.0 sobre `python3 -m http.server` y Google Chrome headless. Informes guardados fuera del repositorio:

- `/tmp/enaide-lh-mobile-optimized.json`
- `/tmp/enaide-lh-desktop-optimized.json`

| Preset | Performance | Accesibilidad | Buenas prácticas | SEO | FCP | LCP | CLS | TBT |
|---|---|---|---|---|---|---|---|---|
| Móvil | **99** | **100** | **100** | **100** | 1,6 s | 1,6 s | 0 | 0 ms |
| Escritorio | **100** | **100** | **100** | **100** | 0,3 s | 0,3 s | 0 | 0 ms |

El 100 móvil de la sesión anterior no se conserva como resultado actual. La optimización de la fotografía redujo su transferencia, pero no cambió las puntuaciones: se mantiene el 99 móvil medido, sin modificar fuentes, diagramas ni diseño.

### 11.4 Comprobación visual

- Captura de escritorio a 1440 × 1100 y captura móvil a 390 × 844 con Google Chrome headless.
- Titular, perfil, navegación, diagrama y disposición inicial comprobados visualmente en ambas capturas.
- La comprobación de la reorganización DOM se hizo sin duplicar secciones y conservando los identificadores existentes.

### 11.5 PDF

- Añadido `scripts/generate-cv.py`: biblioteca estándar de Python + Chrome/Chromium, sin dependencias Python externas.
- Comando: `python3 scripts/generate-cv.py`.
- Resultado inicial comprobado: **3 páginas A4**, con texto extraído idéntico al PDF revisado antes de incorporar el script.
- Tras actualizar la métrica Lighthouse del proyecto, el PDF se regeneró de nuevo con el script: **3 páginas A4**, 90 663 bytes.
- Revisión visual de las 3 páginas: una columna, sin encabezados huérfanos ni viñetas partidas entre páginas.

### 11.6 Optimización de la fotografía

- Original conservado: `assets/img/foto.png`, 1199 × 1312 píxeles y 629 558 bytes; sigue disponible como alternativa y para JSON-LD.
- Nueva versión: `assets/img/foto.webp`, 512 × 560 píxeles y 14 290 bytes, servida mediante `<picture>`.
- Reducción del recurso: aproximadamente 97,7 %, sin cambiar dimensiones de presentación, recorte ni estilos.
- `html-validate` después del cambio: 0 errores y 0 avisos.
- La referencia del proyecto en `cv.md` se actualizó al resultado actual: 99 en rendimiento móvil y 100 en rendimiento de escritorio, accesibilidad, buenas prácticas y SEO, con CLS 0.

### 11.7 Pendientes

- Validación externa de JSON-LD y Open Graph tras publicar, igual que en la sesión anterior. Resultado posterior en §12.

---

## 12. Sesión 15/12/2026 — verificación pública del despliegue

Commit publicado: `7f9b1ee` (`Actualiza perfil senior, proyectos de IA y generación del CV`). Push normal a `origin/main`, sin fuerza.

### 12.1 Igualdad con los archivos locales

GitHub Pages sirvió el contenido actualizado en el primer intento de comprobación:

- `index.html` público: idéntico byte a byte al archivo local.
- `cv.md` público: idéntico byte a byte al archivo local.
- `cv.pdf` público: idéntico byte a byte al archivo local; 3 páginas A4 y 90 663 bytes.
- `llms.txt` público: idéntico byte a byte al archivo local.
- `assets/img/foto.webp`: HTTP 200, `Content-Type: image/webp`, 14 290 bytes.
- `assets/img/og.png`: HTTP 200, `Content-Type: image/png`, 58 726 bytes.

### 12.2 HTML, enlaces y datos estructurados públicos

- `html-validate` sobre el HTML descargado de producción: 0 errores y 0 avisos.
- 0 identificadores duplicados y 0 anclas internas sin destino.
- Orden público comprobado: Perfil → Experiencia → IA aplicada → Proyectos técnicos → Competencias → Formación.
- JSON-LD público: válido al analizarlo como JSON.
- Los 7 repositorios de IA respondieron HTTP 200: `docling-lab`, `rag-contextual-retrieval`, `api-supabase`, `api-gpu-whisper`, `docling-ocr`, `docling-translate` y `docling-vlm-pipe`.

### 12.3 Validadores externos

Petición POST a `https://validator.schema.org/validate` con `url=https://enaide.github.io/`:

```text
URL: https://enaide.github.io/
Errores: 0
Avisos: 0
```

Open Graph: etiquetas `og:description` y `og:image` presentes en el HTML público y la imagen asociada accesible con HTTP 200. No se afirma una validación mediante una herramienta externa de redes sociales; la comprobación realizada es de etiquetas y disponibilidad pública del recurso.

### 12.4 Estado final

No quedan diferencias conocidas entre el commit local, `origin/main` y los archivos servidos por GitHub Pages. Las validaciones funcional, de accesibilidad HTML, de contenido, de PDF y de Schema.org finalizaron sin errores.
