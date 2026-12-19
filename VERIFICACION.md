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

---

## 13. Sesión 16/12/2026 — CLAUDE.md y sincronización del diagrama

### 13.1 CLAUDE.md (hoy `.claude/CLAUDE.md` y `.claude/rules/`, ver §13.4)

Se contrastó cada afirmación con los ficheros y se corrigió o completó:

- La foto (`<picture>`) está en `.hero__text`, no en `<figure class="hero__figure">`.
- Se documenta el script inline del `<head>` (clase `no-js` → `js` y tema guardado), del que depende el CSS.
- La lista de copias sincronizadas incluye el hero `#top`, `<title>` y los campos del JSON-LD; el nº de repositorios aparece en cifra y en letra («Siete» en `llms.txt`).
- Se concreta el subconjunto de Markdown que admite `generate-cv.py`, y que tras una lista hace falta una línea en blanco.
- `styles.css` no tiene sección 6; `@media print` tiene paleta propia; `data-theme="dark"` manda sobre `prefers-color-scheme`.
- `stamp.sh` sustituye, en cada línea de `index.html`, el primer `<time>` con fecha completa (no solo el del pie).
- Regla de commits: mayúscula inicial, presente de indicativo, unos 50 caracteres (máximo 72).

### 13.2 Diagrama

El `<desc>` de `diagrama-ancho.svg` y `diagrama-vertical.svg` decía «El apply no termina hasta validar…», mientras que la copia inline de `index.html` decía «El apply solo se completa tras validar…». Se copió el texto del inline a las dos fuentes. El `diff` documentado en CLAUDE.md (hoy en `.claude/rules/contenido.md`; fuente sin `xmlns` frente al bloque inline) sale vacío en las dos variantes.

### 13.3 Validación de `index.html` en Podman

Node.js no está instalado y no se instala. html-validate se ejecuta en un contenedor de Podman rootless (uid 1000, SELinux en Enforcing), definido en `.claude/rules/validacion.compose.yaml` y descrito en `.claude/rules/validacion.md`. `comandos.md`, `git.md` y `.claude/CLAUDE.md` remiten a esa regla.

```text
$ podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
exit=0
```

- Versión: `html-validate@10.17.1` (fijada en el YAML), imagen `node:22-alpine` (Alpine 3.25.1).
- Resultado: 0 errores y 0 avisos (sin salida, código 0).
- El repositorio se monta en solo lectura: el contenedor lee `index.html` (115483 bytes, igual que en el equipo) y `touch` devuelve «Read-only file system».
- Control negativo: un HTML roto creado en el `/tmp` del contenedor da 4 errores y código 1, así que el código de salida llega bien a través de compose.
- `podman compose down` elimina la red; no queda ningún contenedor.
- Incidente: una primera prueba con el volumen en `:ro,Z` reetiquetó con SELinux las 462 entradas del repositorio (incluido `.git`) a `container_file_t`. Se restauró con `restorecon -R -F .`: quedan 0 entradas con `container_file_t` y `restorecon -n` no encuentra cambios pendientes. El YAML usa ahora `label=disable` sin `z`/`Z`.

### 13.4 Reglas de Claude Code divididas en `.claude/rules/`

`CLAUDE.md` pasó a `.claude/CLAUDE.md`, que ahora solo contiene «Qué es» y un índice. Las reglas se reparten en `.claude/rules/`: `comandos.md`, `contenido.md`, `frontend.md`, `estilo-codigo.md` (nuevo, deducido del código actual) y `git.md`. Incoherencia detectada: la cabecera de `assets/css/styles.css` anunciaba «5 diagrama · 6 secciones», pero en el fichero la sección 5 es «HERO Y DIAGRAMA» y la 6 no ha existido nunca (así desde `2cd41d9`).

### 13.5 Cabecera de `styles.css`

Se corrigió solo el comentario de cabecera: «5 hero y diagrama · 7 pie · 8 movimiento · 9 print». Se mantiene la numeración de los títulos (sin sección 6). No cambia ninguna regla CSS.

### 13.6 Revisión del proceso de commit y de la validación

- README §5 y el comentario de `stamp.sh` ya no proponen `stamp.sh && git add -A && git commit && git push`; remiten al orden de `.claude/rules/comandos.md`.
- `comandos.md`: los commits que solo cambian documentación interna (`README.md`, `VERIFICACION.md`, `.gitignore`, `.claude/`) o comentarios de `scripts/` omiten `stamp.sh` y la validación.
- Criterio de validación: código de salida 0, con `--max-warnings=0` en el YAML. Pruebas en el contenedor (html-validate 10.17.1, Node v22.24.0):

```text
solo un aviso, sin --max-warnings     → exit=0
solo un aviso, con --max-warnings=0   → exit=1 («found too many warnings (maximum: 0)»)
index.html, con --max-warnings=0      → exit=0
```

- Requisitos documentados en `validacion.md`: Podman rootless, proveedor de compose (`/usr/local/bin/docker-compose`), `podman.socket` y red. Incidente: la primera prueba falló con «failed to connect to the docker API at unix:///run/user/1000/podman/podman.sock»; la unidad estaba activa, pero faltaba el fichero del socket (causa desconocida). Se resolvió con `systemctl --user restart podman.socket`.
- `validacion.md` aclara que solo html-validate está fijado; la imagen y las dependencias de npx no.
- `.gitignore` añade `.claude/settings.local.json*` y `__pycache__/`; `git.md` exige añadir los ficheros por su ruta.
- Entradas con `container_file_t`: 0 antes y después de cada ejecución.

---

## 14. Sesión 16/12/2026 — nombre del repositorio, campos del JSON-LD y ubicación

### 14.1 Nombre del repositorio

README §5 decía `enaide/enaide.github.io`. La API de GitHub devuelve `enaide/enaide.github.com` para el remoto y 404 para `enaide/enaide.github.io`. Pages sirve desde `main` / `/` en `https://enaide.github.io/`. Se corrige README §5 a `enaide/enaide.github.com`; las demás menciones a `enaide.github.io` son el dominio y no cambian.

### 14.2 Copias de `cv.md` en `.claude/rules/contenido.md`

- Confirmado por el usuario: el hero `#top`, el `<title>` y el JSON-LD siguen a `cv.md` (fila 1 y 2 de la tabla). Las 73 entradas de `knowsAbout` aparecen en `cv.md` (comprobación por subcadena) y `alumniOf` coincide con la Formación.
- La fila 2 añade `address`, `sameAs` y `knowsLanguage`, que también repiten datos de `cv.md` (líneas 5, 7 y la de idiomas).
- La 2.ª frase de la `description` del JSON-LD («Proyectos públicos de Terraform…», desde `7f9b1ee`) no está literal en `cv.md`, pero resume su contenido; se mantiene.

### 14.3 Ubicación y permiso de trabajo

La v2.2 (`8100d0f`) cambió la cabecera de `cv.md` de «A Coruña, Galicia (España)» a «A Coruña, España · Residencia y permiso de trabajo vigentes», sin tocar las copias. Decisión del usuario: el permiso de trabajo no se muestra en la página. `cv.md` pasa a «A Coruña, Galicia (España) · Residencia y permiso de trabajo vigentes»; el hero, el pie de `index.html` y `llms.txt` siguen con «A Coruña, Galicia (España)». La excepción queda en `contenido.md` § Excepciones deliberadas. `cv.md` y `cv.pdf` se publican en el mismo dominio (enlazados desde `index.html` y en `sitemap.xml`), así que el dato sigue siendo público por esa vía.

### 14.4 Proceso antes del commit

```text
$ python3 scripts/generate-cv.py
3 páginas · 594.96 x 841.92 pts (A4) · 90676 bytes
$ ./scripts/stamp.sh
updated: 2026-12-16        (sin cambios: la fecha ya era 2026-12-16)
$ podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
exit=0
```

- `pdftotext` de la página 1 muestra «A Coruña, Galicia (España) · Residencia y permiso de trabajo vigentes».
- html-validate 10.17.1: 0 errores y 0 avisos; `index.html` 115483 bytes, sin cambios en esta sesión. Solo hay ruido de compose y npm («npm warn deprecated glob@13.0.7», aviso de nueva versión de npm).
- `podman compose down` elimina la red. Entradas con `container_file_t`: 0.

---

## 15. Sesión 17/12/2026 — red del contenedor de validación

### 15.1 Incidente: compose no crea su red

Conectado a otra wifi (el 16/12 se usó *tethering* USB del móvil), la validación falló antes de arrancar el contenedor:

```text
$ podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
failed to create network cv-validacion_default: … netavark (exit code 1): could not find free subnet from subnet pools
exit=1
```

- Causa: la wifi asigna `10.220.148.130/8` en `wlp4s0` (ruta `10.0.0.0/8`, pasarela `10.128.128.128`). Compose crea siempre una red puente `<proyecto>_default`, y netavark reserva para ella una `/24` del pool `10.89.0.0/16`–`10.255.0.0/16`, descartando las que se solapan con redes del equipo; con una `/8` no queda ninguna. `podman network create` sin subred falla igual; con `--subnet 192.168.250.0/24`, funciona.
- No es un fallo de `index.html`: no se dio por aprobado hasta validar con la corrección.

### 15.2 Corrección: `network_mode: pasta`

- `validacion.compose.yaml` añade `network_mode: pasta`: el contenedor tiene su propio espacio de nombres de red y sale por pasta, sin puente ni subred. Funciona con cualquier red del equipo y compose ya no crea redes, así que sobra `down`.
- Alternativas probadas o descartadas: `network_mode: host` también funciona con compose, pero el contenedor compartiría la red del equipo (incluido `127.0.0.1`); fijar una subred en el YAML o `default_subnet_pools` en `containers.conf` solo traslada el riesgo de choque a otro rango.
- `validacion.md`: nuevo requisito `pasta` (paquete `passt`, instalado: `passt-0^20261204.ga39d958-1.fc45`; Podman 6.2.1, backend netavark); se quita `down` de «Cómo»; se prohíbe quitar `network_mode: pasta` o cambiarlo por `host`, con el error que aparecería.
- Se borró la red huérfana `rules_default` (`10.89.0.0/24`, proyecto `rules`), creada el 16/12 antes de fijar `name: cv-validacion`. Solo queda la red `podman`.

### 15.3 Validación

```text
$ podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
exit=0
```

- html-validate 10.17.1: 0 errores y 0 avisos; `index.html` 115483 bytes, sin cambios. Ruido de npm: «npm warn deprecated glob@13.0.7» y aviso de nueva versión.
- Volumen: `/src` montado `ro`; el contenedor lee el repositorio completo y `touch /src/…` devuelve «Read-only file system». El HOME del contenedor (`/root`) es escribible, como necesita npx.
- Tras la ejecución no queda ninguna red `cv-validacion_*`. Entradas con `container_file_t`: 0.

### 15.4 Configuración del volumen

- `podman compose config` resuelve `../..` a la raíz del repositorio: `type: bind`, `target: /src`, `read_only: true`, sin `z`/`Z`; `security_opt: label=disable`. SELinux en Enforcing.
- Dentro del contenedor, `/src` es el único montaje del equipo (`ro`). Los 334 ficheros del repositorio (los mismos que en el equipo, `.git` incluido) se leen; también `cv.pdf` (600), porque el root del contenedor es el uid 1000.
- Bloqueados: crear fichero o carpeta, borrar, `chmod`, añadir a `index.html`, escribir en `.git` y `mount -o remount,rw /src` (sin `CAP_SYS_ADMIN`). Después, `git status` y los permisos no cambian; `container_file_t`: 0.
- Consecuencia de `label=disable`: el proceso corre como `unconfined_u:unconfined_r:spc_t:s0`, sin confinamiento de SELinux. Lo limitan el montaje `:ro`, el modo rootless y que solo se monta el repositorio. Se anota en `validacion.md`, que prohíbe añadir otros volúmenes del equipo.

### 15.5 Revisión cruzada de la documentación

- Se borró `progress.md` (resumen de decisiones del 16/12, nunca versionado); las decisiones vigentes están en `.claude/` y su detalle en §13–§15.
- Búsqueda de `compose`, `down`, `html-validate`, `podman` y `progress.md` en el repositorio: solo citan `down` §13 y §14, que son históricas y no se tocan. `.claude/CLAUDE.md`, `comandos.md`, `git.md` y `frontend.md` remiten a `validacion.md` sin repetir el comando: no cambian.
- `validacion.md`: con `pasta`, compose ya no imprime «Network…»; el ruido real es «>>>> Executing external compose provider…», «Container…», «npm warn…» y «npm notice…». Se corrige la lista.
- README §4, paso 7, decía solo «Ejecuta `stamp.sh` antes de hacer commit», sin el PDF, la validación ni `VERIFICACION.md`; ahora remite al orden de `comandos.md`, como §5.
- El comando de `validacion.md` coincide con el comentario del YAML; `name: cv-validacion`, la versión `10.17.1` y `--max-warnings=0` coinciden entre el YAML, la regla y §15.3.

```text
$ podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
exit=0
```

- html-validate 10.17.1: 0 errores y 0 avisos; `index.html` sin cambios. Después: solo la red `podman`, `container_file_t`: 0 y `git status` sin ficheros nuevos.
- Commit solo de documentación (`.claude/`, `README.md`, `VERIFICACION.md`): se omiten `stamp.sh` y la validación obligatoria, según `comandos.md`.

---

## 16. Sesión 17/12/2026 — reglas de Claude Code por disparador

### 16.1 Objetivo y decisiones del usuario

Reducir el contexto que cargan las reglas sin perder información y hacerlas explícitas para modelos más pequeños. La documentación oficial recomienda menos de 200 líneas **por fichero** CLAUDE.md (ya se cumplía: el mayor tenía 55). Aquí se reduce el total que se carga en cada escenario.

Decisiones del usuario:

- Un commit solo de documentación anota siempre en `VERIFICACION.md` (paso 4).
- Un commit que cambia `validacion.compose.yaml` pasa la validación (pasos 3 y 4, sin `stamp.sh`).
- Un cambio de código de `scripts/` sigue los pasos 2, 3 y 4.
- Cuándo hace falta Lighthouse: sin cambios (pendiente de decidir).

### 16.2 Incoherencias corregidas

- `estilo-codigo.md` decía que fuera de la sección 1 solo hay hexadecimales en la paleta de print, pero `styles.css:136` tiene `fill: #000` en `.icon` (sección 2). Se documenta como excepción existente; el CSS no cambia.
- El glob `assets/**/*.svg` cargaba 54 líneas de estilo al abrir los iconos Devicon, que se copian literalmente. Ahora ninguna regla de estilo se aplica a los SVG, y `frontend.md` dice que los iconos de terceros no se reformatean.
- `git.md` repetía un resumen del orden de `comandos.md` sin la excepción de la documentación; ahora remite a él.
- Con la regla anterior, un commit que solo cambiaba el YAML de validación se saltaba la validación; ahora la tabla de `comandos.md` la exige.

### 16.3 Nueva estructura

| Fichero | Se carga | Origen |
| --- | --- | --- |
| `CLAUDE.md` | Siempre | Qué es, índice; recibe «General» de `estilo-codigo.md` y la línea del README de `frontend.md` (ahora solo §1 y §2) |
| `comandos.md` | Siempre | Orden de commit como tabla de decisión y formato de `VERIFICACION.md` |
| `git.md` | Siempre | Sin el resumen duplicado; prohíbe `-A`, `.` y `--all`; criterio de §12.1 tras publicar |
| `validacion.md` | Siempre | Comando, criterio, versión; enrutado de los fallos del entorno |
| `validacion-entorno.md` | `validacion.compose.yaml` | Requisitos, SELinux y red de `validacion.md` |
| `contenido.md` | `cv.md`, `index.html`, `llms.txt` | Sincronización, `grep` del nº de repositorios, anclas y excepciones |
| `cv-markdown.md` | `cv.md`, `generate-cv.py` | Markdown del conversor, de `contenido.md` |
| `frontend.md` | `index.html`, `assets/{css,js,img}/**` | Recibe el diagrama (con los dos `diff` completos) y los iconos de `contenido.md` |
| `estilo-{html,css,js,scripts}.md` | Su fichero o carpeta | Sustituyen a `estilo-codigo.md` |

`.claude/settings.local.json` (no versionado): `git push` pasa de `allow` a `ask`, y se deniegan `git add -A`, `git add .` y `git add --all`.

### 16.4 Comprobaciones

- **Cero pérdidas:** cada línea no vacía de las 7 reglas de `HEAD` se buscó en las nuevas (espacios normalizados). Las 39 que no aparecen literalmente son las reescrituras de §16.2 y §16.3: la tabla índice, los pasos 1 y 4 y su excepción, `git.md`, la frase inicial y la de «Suspendido» de `validacion.md`, los encabezados, el diagrama, los iconos y las anclas movidos, y la línea de hexadecimales corregida.
- Los dos `diff` del diagrama de `frontend.md` salen vacíos.
- El `grep` del nº de repositorios devuelve 6 líneas de `index.html`, 2 de `cv.md` y 1 de `llms.txt`.
- Líneas cargadas por escenario (antes → después): arranque 168 → 133; `index.html` 257 → 230; `styles.css` 257 → 202; `main.js` 257 → 194; SVG de `assets/img` 257 → 184; `cv.md` 168 → 181; `generate-cv.py` 222 → 169; `stamp.sh` 222 → 153; YAML 168 → 172. Al arrancar, 11 930 → 8 683 bytes. Si una sesión carga todas las reglas, suman 333 líneas (antes 257).
- `settings.local.json` sigue siendo JSON válido.
- Commit solo de documentación: se omiten `stamp.sh` y la validación (pasos 2 y 3) y se anota esta sección (paso 4).

---

## 17. Sesión 19/12/2026 — nuevo titular del CV

### 17.1 Cambio

El titular de `cv.md` pasa de «Ingeniero DevOps Senior · Terraform · Ansible · Kubernetes · AWS · IA aplicada» a «Ingeniero DevOps Senior | Infraestructura como código en AWS con Terraform y Ansible | Kubernetes · Docker · CI/CD · Linux».

Sincronización según `contenido.md`:

- `index.html`, hero: `p.hero__title` copia el titular nuevo.
- `index.html`, JSON-LD: `knowsAbout` añade «Infraestructura como código», «CI/CD» y «Linux», que el titular nombra y no estaban. `jobTitle` («Ingeniero DevOps Senior») no cambia.
- `<title>`, `meta description`, `og:*`, `twitter:*` y `llms.txt` no cambian: no reproducen el titular y su contenido sigue siendo cierto.

### 17.2 Pasos 1 a 3

```text
$ python3 scripts/generate-cv.py
PDF generado: /home/enaide/Documents/CV/enaide.github.com/cv.pdf
3 páginas · 594.96 x 841.92 pts (A4) · 90925 bytes
$ ./scripts/stamp.sh
updated: 2026-12-19
$ podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
EXIT=0
```

html-validate 10.17.1: aprobado, sin problemas listados.

### 17.3 Publicación

Commit `ca87c20` («Actualiza el titular del CV»). El push sube también `90416e6`, que estaba pendiente.

```text
$ git push origin main
To github.com:enaide/enaide.github.com.git
   d537a6e..ca87c20  main -> main
```

Comprobación de §12.1, con `curl` y `cmp` contra los ficheros locales. Pasa al tercer intento, unos 40 s después del push:

```text
/ → HTTP 200 · idéntico
/cv.md → HTTP 200 · idéntico
/cv.pdf → HTTP 200 · idéntico
/sitemap.xml → HTTP 200 · idéntico
```

---

## 18. Sesión 19/12/2026 — nuevo extracto profesional

### 18.1 Cambio

El «Extracto profesional» de `cv.md` pasa de 2 a 5 párrafos: perfil, proyectos de 2026 (Terraform, Ansible, Helm, Podman), Cognidatum, trayectoria desde 2007 y búsqueda de empleo.

Revisión de datos contra la experiencia del propio CV:

- AWS 2018–2023 (Fivana, Datamartin), Jenkins (Datamartin), Kubernetes y Docker (Getronics), desarrollo 2018–2025 y RHEL 9 en tres máquinas (ansible-wordpress): coinciden.
- Ajuste: «21 servicios de 14 plataformas» pasa a «21 servicios de 14 plataformas y componentes», como en la experiencia de Cognidatum.

Sincronización según `contenido.md`:

- `index.html`, `#perfil`: los mismos 5 párrafos, salvo «Tengo residencia y permiso de trabajo vigentes» (excepción deliberada). `github.com/enaide` es un enlace con `rel="me noopener"`.
- El extracto ya no menciona los 7 repositorios de IA. El `grep` del nº de repositorios devuelve 5 líneas de `index.html`, 1 de `cv.md` y 1 de `llms.txt`.
- `<head>`, JSON-LD y `llms.txt` no cambian: no copian el extracto y lo que dicen sigue siendo cierto.

### 18.2 Pasos 1 a 3

```text
$ python3 scripts/generate-cv.py
PDF generado: /home/enaide/Documents/CV/enaide.github.com/cv.pdf
3 páginas · 594.96 x 841.92 pts (A4) · 91698 bytes
$ ./scripts/stamp.sh
updated: 2026-12-19
$ podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
EXIT=0
```

html-validate 10.17.1: aprobado, sin problemas listados. `sitemap.xml` no cambia: ya tenía la fecha de hoy.

---

## 19. Sesión 19/12/2026 — experiencia en Cognidatum

### 19.1 Cambio

Puntos de Cognidatum en `cv.md`:

- VPS concretado como «Linux (Ubuntu)» y servicios «en contenedores».
- Servicios de datos con «volúmenes persistentes y comprobaciones de estado (healthchecks)».
- Nuevo: copias de seguridad periódicas con cron de PostgreSQL y MariaDB (pg_dump, mariadb-dump) y de los volúmenes Docker en un destino separado. Dato confirmado por el usuario; las evidencias no se conservan.
- Nuevo: monitorización con Portainer y los logs de los contenedores. El usuario prefiere la redacción «Hice la monitorización…» a «Monitoricé…»; se cambia en un commit posterior (§19.3).
- WordPress: se quita BuddyPress de la lista de sitios («entre ellos Cognidatum y La Ponina») y cada sitio tiene su base de datos lógica en MariaDB.
- Orden: datos, copias, monitorización y WordPress. cron no se añade a Habilidades.

Sincronización según `contenido.md`:

- `index.html`, `#experiencia`: los mismos puntos en el mismo orden.
- `llms.txt`: el resumen de Cognidatum añade el VPS Ubuntu y las copias de seguridad.
- `<head>` y JSON-LD no cambian.

### 19.2 Pasos 1 a 3

```text
$ python3 scripts/generate-cv.py
PDF generado: /home/enaide/Documents/CV/enaide.github.com/cv.pdf
3 páginas · 594.96 x 841.92 pts (A4) · 93127 bytes
$ ./scripts/stamp.sh
updated: 2026-12-19
$ podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
EXIT=0
```

html-validate 10.17.1: aprobado, sin problemas listados. `sitemap.xml` no cambia: ya tenía la fecha de hoy.

### 19.3 Redacción de la monitorización

«Monitoricé los servicios…» pasa a «Hice la monitorización de los servicios…» en `cv.md` y en `index.html`, a petición del usuario. `llms.txt` no menciona la monitorización.

```text
$ python3 scripts/generate-cv.py
PDF generado: /home/enaide/Documents/CV/enaide.github.com/cv.pdf
3 páginas · 594.96 x 841.92 pts (A4) · 93131 bytes
$ ./scripts/stamp.sh
updated: 2026-12-19
$ podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
EXIT=0
```

html-validate 10.17.1: aprobado, sin problemas listados.

---

## 20. Sesión 19/12/2026 — experiencia en Corporación CIMEX

### 20.1 Cambio

Los puntos de CIMEX en `cv.md` pasan de 4 a 5, con los mismos datos:

- Un punto por área: virtualización (vSphere 5.1, HP DL380p G8, SAN P2000 iSCSI), servidores (Linux primero, después Windows y SQL Server) y red (routers Cisco y NetFlow Analyzer).
- OSRI desarrollado («Oficina de Seguridad para las Redes Informáticas») y por delante de Western Union Statistic.
- Verbos variados para no repetir «Administré»: «Gestioné» la virtualización, «Mantuve» la red y «supervisé» el tráfico.

Sincronización según `contenido.md`:

- `index.html`, `#experiencia`: los mismos 5 puntos en el mismo orden. `llms.txt` no menciona CIMEX.

### 20.2 Pasos 1 a 3

```text
$ python3 scripts/generate-cv.py
PDF generado: /home/enaide/Documents/CV/enaide.github.com/cv.pdf
3 páginas · 594.96 x 841.92 pts (A4) · 93747 bytes
$ ./scripts/stamp.sh
updated: 2026-12-19
$ podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
EXIT=0
$ diff <(puntos de CIMEX en cv.md) <(puntos de CIMEX en index.html)
(sin diferencias)
```

html-validate 10.17.1: aprobado, sin problemas listados.

---

## 21. Sesión 19/12/2026 — fecha de inicio en Cognidatum

### 21.1 Cambio

El periodo de Cognidatum en `cv.md` pasa de «2025–09/2026» a «09/2025–09/2026».

Sincronización según `contenido.md`:

- `index.html`, `#experiencia`: la misma fecha en `p.job__meta`.
- `llms.txt`, experiencia reciente: «Cognidatum (09/2025–09/2026)». El perfil («durante 2025–2026») no cambia.

### 21.2 Pasos 1 a 3

```text
$ python3 scripts/generate-cv.py
PDF generado: /home/enaide/Documents/CV/enaide.github.com/cv.pdf
3 páginas · 594.96 x 841.92 pts (A4) · 93743 bytes
$ ./scripts/stamp.sh
updated: 2026-12-19
$ podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
EXIT=0
```

html-validate 10.17.1: aprobado, sin problemas listados.

### 21.3 Publicación

Commit `f905aa2` («Corrige la fecha de inicio en Cognidatum»).

```text
$ git push origin main
To github.com:enaide/enaide.github.com.git
   290ad9e..f905aa2  main -> main
```

Comprobación de §12.1, con `curl` y `cmp` contra los ficheros locales:

```text
/ → HTTP 200 · idéntico
/cv.md → HTTP 200 · idéntico
/cv.pdf → HTTP 200 · idéntico
/sitemap.xml → HTTP 200 · idéntico
```
