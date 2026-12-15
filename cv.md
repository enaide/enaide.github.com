# Enaide Corrales Fernández

Ingeniero DevOps Senior · Terraform · Ansible · Kubernetes · AWS · RHEL con SELinux

A Coruña, España · Residencia y permiso de trabajo vigentes

ecfcode@gmail.com · +34 644 753 633 · enaide.github.io · linkedin.com/in/enaide · github.com/enaide · docker.io/ecfcode

---

## Extracto profesional

Ingeniero DevOps con casi dos décadas en TI repartidas en cuatro etapas: desarrollé software en Desoft (2007–2009), administré redes, virtualización y servidores Linux y Windows en el sector salud y en CIMEX (2009–2018), construí aplicaciones Java/Spring, Angular y serverless en AWS (2018–2025) y operé la infraestructura cloud de un proyecto personal de servicios digitales (2025–2026). Ese recorrido me dejó una convicción práctica: las plataformas se diseñan mejor cuando uno ha estado en los dos lados, el que despliega y el que opera.

Construyo entornos reproducibles y seguros por defecto: infraestructura como código con Terraform y Ansible, clústeres Kubernetes con kubeadm y Helm, contenedores rootless con Podman e imágenes distroless sin root, todo sobre RHEL y Amazon Linux con SELinux activo. Cada decisión de ingeniería queda documentada con su beneficio, sus riesgos abiertos y los pasos pendientes antes de producción. En 2025 mantuve en paralelo una línea de laboratorios de IA aplicada sobre documentos —parsers, OCR con modelos de visión, búsqueda híbrida, recuperación aumentada y transcripción— con los modelos ejecutados en local siempre que fue posible. Estoy en búsqueda activa de mi siguiente posición DevOps en España, con incorporación inmediata.

---

## Experiencia profesional

### Administrador de infraestructura cloud — Cognidatum, proyecto personal de servicios digitales
Galicia, España · 04/2025 – 09/2026

- Aprovisioné y administré entornos Linux en VPS de Contabo con arquitecturas en contenedores Docker y gestión centralizada en Portainer para las aplicaciones del proyecto, incluidas instancias de WordPress.
- Configuré Traefik y Nginx como proxies inversos con terminación TLS automática y balanceo de carga para el conjunto de aplicaciones del entorno.
- Desplegué, securicé y mantuve PostgreSQL, MariaDB y Redis como capa de datos de las aplicaciones.

### Desarrollador backend — Getronics (cliente: Generalitat de Catalunya)
España · 06/2024 – 03/2025

- Desarrollé componentes backend en Java 17 y Spring Boot 3.x con JUnit 5 para el sistema de gestión de expedientes y trámites de inmigración de la Generalitat de Catalunya, sobre microservicios desplegados en Kubernetes y Docker.
- Cubrí el ciclo completo del componente: análisis de requisitos, diseño, desarrollo, corrección de errores y soporte técnico.

### Desarrollador web full stack — Vortechgroup PCI (cliente: Gobierno de Andalucía)
España · 08/2023 – 04/2024

- Desarrollé componentes y APIs con React y Spring Boot 3.x (Spring Data JPA, Spring Security) para el sistema de control horario de recursos humanos del Gobierno de Andalucía, con despliegues en Docker y control de versiones en GitHub.
- Escribí las consultas SQL del sistema y corregí los errores reportados en producción.

### Desarrollador Angular senior — Datamartin
Buenos Aires, Argentina · 04/2022 – 06/2023

- Construí el frontend de Hospitality Concierge, sistema de gestión de citas, con Angular y TypeScript, e integré los servicios AWS (GraphQL, Amplify, S3) que lo respaldaban.
- Trabajé con integración continua en Jenkins sobre Bitbucket y despliegues en Docker.

### Ingeniero full stack senior — Fivana
Santiago de Chile · 07/2018 – 04/2022

- Desarrollé el frontend y el backend del backoffice de factoring para pymes con Angular, TypeScript y Spring Boot 2.x (Spring Data JPA, Spring Security).
- Di soporte técnico a los microservicios serverless en AWS (GraphQL, Amplify, S3, SQS) que operaban el negocio de financiamiento.

### Desarrollador móvil — Datacimex (Corporación CIMEX)
La Habana, Cuba · 02/2018 – 06/2018

- Desarrollé aplicaciones móviles de comercio electrónico para la Corporación CIMEX con Android, Ionic, Angular y PHP/Laravel.

### Ingeniero de redes TIC y seguridad informática — Corporación CIMEX, nodo Holguín
Holguín, Cuba · 11/2011 – 01/2018

- Administré la red corporativa de transmisión de datos y servicios de la división Holguín sobre VMware vSphere 5.1 en servidores HP DL380p G8, SAN HP P2000 G3 MSA iSCSI y routers de cinco series Cisco (2811, 1941, 1841, 2600, 1700), con monitorización de tráfico en ManageEngine NetFlow Analyzer.
- Administré Windows Server 2003 y 2008 R2 con SQL Server 2008 R2, servidores Linux CentOS y Ubuntu, e instalé los sistemas Western Union de la división.
- Diseñé y desarrollé Western Union Statistic, sistema interno de reportes y distribución de ventas en USD (04/2017 – 11/2017, proyecto de Datacimex), con Python, Django y MongoDB.
- Obtuve la máxima calificación en las auditorías de seguridad del OSRI en todos los departamentos auditados de la división.

### Administrador de redes — Dirección Provincial de Salud
Holguín, Cuba · 2009 – 2011

- Administré los servidores Linux y Windows y la red de datos que conectaba los centros de salud de la provincia.

### Analista de sistemas y desarrollador de software — Desoft, sucursal Holguín
Holguín, Cuba · 2007 – 2009

- Desarrollé aplicaciones de escritorio y web en Java/Spring, PHP (Symfony, Drupal, CakePHP) y C#/ASP.NET, con modelado UML.

---

## Proyectos técnicos

Laboratorios propios, con documentación pública de decisiones, riesgos y limitaciones, en github.com/enaide.

### Clúster Kubernetes en AWS con Terraform — terraform-k8s-cluster · 11/2026 – en curso

Automaticé el aprovisionamiento de un clúster de tres nodos EC2 Spot (un control-plane, dos workers) sobre Amazon Linux 2023 con Terraform y estado remoto en S3: bootstrap por fases con scripts en S3, join command distribuido como SecureString en SSM Parameter Store sin SSH entre nodos, y apply completado solo tras validar los tres nodos en estado Ready. Red Calico con Tigera operator, Security Groups por rol e IAM de mínimo privilegio.

### Despliegue LAMP automatizado en RHEL 9 — ansible-wordpress · 11/2026

Automaticé con Ansible un stack LAMP sobre tres VMs RHEL 9 en Vagrant: playbook único con pre-flight, hardening de MariaDB (bind local, sin cuentas por defecto), SELinux activo y verificación end-to-end HTTP 200.

### Servicio Node.js reproducible — api-config-store / helm-api-config-store · 11/2026

Construí un servicio Node.js 24 con Express y PostgreSQL 17: imagen distroless sin root ni shell en producción, healthcheck ejecutado por el propio binario y apagado ordenado ante SIGTERM; chart de Helm 4 con PostgreSQL como dependencia y securityContext endurecido.

### Plantilla multi-stack con Podman — podman-micro-services · 11/2026

Empaqueté cuatro stacks (.NET 8, Go 1.27, Node.js 24, Python 3.13/FastAPI) en un único docker-compose.yaml con ocho servicios en perfiles dev y prod, Dockerfiles multi-stage y producción sin root en los cuatro casos.

### Sitio personal estático — enaide.github.io · 11/2026

Construí el sitio que publica este CV en HTML, CSS y JavaScript vanilla, sin frameworks ni dependencias en ejecución: Lighthouse 100 en las cuatro categorías y CLS 0, verificadas en Chromium headless.

---

## Proyectos de IA aplicada

Laboratorios propios de 2025 con modelos ejecutados en local siempre que fue posible: conversión y análisis de documentos, búsqueda híbrida, recuperación aumentada y transcripción de audio. Documentados en github.com/enaide.

### Pipeline documental asíncrono con FastAPI, Celery y Docling — docling-lab · 07/2025 – 09/2025

Construí un servicio de procesamiento documental que convierte PDF a Markdown e imágenes de forma síncrona y por lotes, y encola trabajos asíncronos en Celery con Redis como broker y backend, separando workers de CPU y de GPU por cola (cpu_tasks y gpu_tasks) y desactivando la visibilidad de CUDA en el worker de CPU. Añadí captioning de imágenes con SmolVLM2-2.2B-Instruct en GPU, fragmentación del Markdown por tokens con HybridChunker de Docling, generación de embeddings con nomic-embed-text-v1.5 y un trabajo que encadena conversión y fragmentación. Implementé un lock de Redis para impedir lotes concurrentes, con respuesta 409 Conflict y estado consultable por job_id. El servicio nació de un banco de pruebas de notebooks (n8n-lab) donde evalué conversión simple, por lotes y personalizada, fragmentación y descripción de imágenes con varios modelos de visión antes de fijar la arquitectura.

### Recuperación aumentada sobre un corpus de código — rag-contextual-retrieval · 06/2025 – 07/2025

Monté un laboratorio de recuperación aumentada sobre un corpus de 90 documentos y 737 fragmentos de código en varios lenguajes (Rust, C/C++ y Java), con un conjunto de evaluación de 248 consultas con documentos y fragmentos dorados: almacén vectorial en memoria con embeddings voyage-2, similitud por producto punto, caché de consultas y persistencia en pickle. El cuaderno documenta el pipeline base —fragmentación por encabezados, embedding y similitud— como punto de partida del patrón de recuperación contextual de Anthropic, y separa el almacén vectorial en un módulo reutilizable con validación de duplicados.

### Evaluación de pipelines documentales con Docling — docling-ocr / docling-translate / docling-vlm-pipe · 07/2025

Evalué tres enfoques sobre el mismo tipo de entrada: conversión a Markdown con el pipeline clásico de Docling y con su pipeline VLM conectado a un modelo de visión servido por Ollama (gemma3:4b y granite3.3, OCR página a página), traducción elemento a elemento al alemán con granite3.1-dense conservando tablas e imágenes embebidas, y encadenado con LlamaIndex (DoclingReader y VectorStoreIndex) más modelos de Ollama y HuggingFace para consultar un informe en lenguaje natural. Documenté qué opciones del parser cambian el resultado y qué dependencias declaradas del entorno no llegaban a usarse.

### API de búsqueda híbrida sobre Supabase — api-supabase · 06/2025

Desarrollé una API de búsqueda híbrida sobre Supabase: FastAPI con factory de aplicación, lifespan para inicializar clientes, CORS y middleware de logging con identificador de petición, embeddings generados contra Ollama (nomic-embed-text, 768 dimensiones) con reintentos y retroceso exponencial, y fusión de resultados textuales y vectoriales con Reciprocal Rank Fusion mediante la función RPC hybrid_search_v2_with_details. Expuse /search en GET y POST, /embeddings y /search/by_vector bajo el prefijo /api/v1, más un /health que verifica Supabase y Ollama por separado, y refactoricé la primera versión monolítica en capas de api, core, models y exceptions.

---

## Habilidades

- Infraestructura como código: Terraform (1.6+, provider AWS 6.x, backend S3, templatefile, null_resource), Ansible (playbooks, handlers, Vault, idempotencia, ansible-navigator), Vagrant, VirtualBox
- Kubernetes: kubeadm (control-plane y workers), Helm 4 (charts, dependencias, helm-diff), Calico (Tigera operator, VXLAN), minikube, securityContext endurecido, Secrets
- Contenedores: Podman rootless (keep-id, SELinux), Docker, Compose (perfiles, healthchecks, userns), Dockerfiles multi-stage, imágenes distroless y scratch, usuarios no root, Dev Containers, Portainer
- AWS: EC2 (Spot, AMI, user_data, IMDSv2), VPC y Security Groups, IAM de mínimo privilegio (roles, instance profiles), S3, SSM Parameter Store, SQS, Amplify
- Linux y sistemas: RHEL 9, Fedora, Amazon Linux 2023, CentOS, Ubuntu; SELinux, firewalld, systemd, Bash; VMware vSphere, SAN iSCSI, Windows Server
- Redes, proxies y TLS: Traefik, Nginx, Apache httpd, PHP-FPM, terminación TLS automática, proxies inversos, balanceo; routers Cisco, NetFlow
- Bases de datos: PostgreSQL, MariaDB/MySQL, Redis, MongoDB, SQL Server, Oracle (administración, certificación de 40 horas)
- IA aplicada y documentos: Docling (conversión PDF a Markdown, HybridChunker, exportación de tablas y figuras), LlamaIndex (DoclingReader, VectorStoreIndex), modelos de visión autoalojados (SmolVLM2-2.2B, gemma3, granite-vision), Ollama, embeddings (nomic-embed-text-v1.5, voyage-2), faster-whisper (ASR)
- Procesamiento asíncrono y búsqueda: Celery (colas por recurso, task routing), Redis (broker, backend, locks distribuidos), búsqueda híbrida con Reciprocal Rank Fusion sobre RPC de Supabase, FastAPI (factory, lifespan, middleware), Pydantic
- CI/CD y herramientas: Git, GitHub, Bitbucket, Jenkins, Jira, VS Code
- Base de desarrollo (2007–2026): Java 17/Spring Boot 3, Node.js 24/Express, Python (Django, FastAPI), Go, C#/.NET, Angular, React, TypeScript, PHP/Laravel, GraphQL

---

## Formación, certificaciones e idiomas

- Administración de bases de datos Oracle (IFCT005PO, 40 horas, presencial) — CAS Training, 07/2026
- Certificado profesional de Google: Automatización de TI con Python (incluye Configuration Management and the Cloud) — Coursera, 2025
- AWS Technical Essentials y Architecting on AWS — formación oficial AWS, Santiago de Chile, 2021
- Ingeniero en Ciencias Informáticas — Universidad de Ciencias Informáticas, La Habana, 2002–2007
- Postgrados de GNU/Linux (2008), Administración de Redes (2008) y Programación Avanzada en Java (2009), evaluados con Excelente — Universidad de Holguín
- Idiomas: Español (nativo) · Inglés (B1, CEFR — comprensión y expresión orales y escritas)
