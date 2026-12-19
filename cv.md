# Enaide Corrales Fernández

Ingeniero DevOps Senior | Infraestructura como código en AWS con Terraform y Ansible | Kubernetes · Docker · CI/CD · Linux

A Coruña, Galicia (España) · Residencia y permiso de trabajo vigentes

ecfcode@gmail.com · +34 644 753 633 · enaide.github.io · linkedin.com/in/enaide · github.com/enaide · docker.io/ecfcode

---

## Extracto profesional

Ingeniero DevOps Senior. Automatizo infraestructura en AWS con Terraform y Ansible, y despliego y opero servicios en contenedores con Docker, Podman y Kubernetes sobre Linux. Trabajo también con Git, Bash y Python.

En 2026 automaticé con Terraform un clúster Kubernetes de tres nodos EC2 Spot en AWS, con estado remoto en S3, el join command en SSM Parameter Store sin SSH entre nodos, red Calico e IAM de mínimo privilegio. Con Ansible desplegué un stack LAMP en tres máquinas RHEL 9 con SELinux activo, hardening de MariaDB y verificación de punta a punta. Empaqueté servicios con Helm 4, Podman e imágenes distroless sin root.

En mi proyecto Cognidatum desplegué y administré 21 servicios de 14 plataformas y componentes con Docker Swarm, con Traefik y Nginx como proxies inversos, TLS automático con Let's Encrypt, healthchecks y bases de datos PostgreSQL, MariaDB y Redis con persistencia.

Trabajo en TI desde 2007 y tengo experiencia en administración de infraestructura desde 2009: redes y servidores Linux y Windows, VMware vSphere y monitorización de tráfico con NetFlow. Entre 2018 y 2025 fui desarrollador: trabajé con AWS entre 2018 y 2023, con integración continua (CI/CD) en Jenkins y con microservicios desplegados en Kubernetes y Docker. Por eso conozco los dos lados: el código y la infraestructura donde corre.

Busco una posición DevOps en España con incorporación inmediata. Tengo residencia y permiso de trabajo vigentes. El código de mis proyectos está en github.com/enaide.

---

## Experiencia profesional

### Ingeniero DevOps Senior — Cognidatum
Proyecto personal de servicios digitales · Galicia, España · 09/2025–09/2026

- A lo largo del proyecto desplegué y administré 21 servicios en contenedores —14 plataformas y componentes— con Docker Swarm en 1 VPS Linux (Ubuntu) de Contabo, gestionados con Portainer y organizados en 3 redes Docker externas.
- Configuré Traefik v3.4 y Nginx 1.28 como proxies inversos para 14 routers y 15 nombres de host, con redirección de HTTP a HTTPS, terminación TLS y certificados automáticos mediante Let's Encrypt.
- Administré 3 servicios de datos —PostgreSQL 17 con pgvector, MariaDB 11.8 y Redis 7— con volúmenes persistentes y comprobaciones de estado (healthchecks).
- Programé con cron copias de seguridad periódicas de PostgreSQL y MariaDB con pg_dump y mariadb-dump, y de los volúmenes Docker, en un destino separado.
- Hice la monitorización de los servicios con Portainer y con los logs de los contenedores.
- Desplegué 3 sitios WordPress 6.8.3 con PHP 8.3-FPM —entre ellos Cognidatum y La Ponina—, cada uno con su propia base de datos lógica en MariaDB 11.8, volúmenes persistentes, healthchecks, caché FastCGI y limitación de peticiones.
- Implementé n8n en 3 roles especializados —editor, webhook y worker— y desplegué Chatwoot y Typebot con 2 servicios cada uno, además de MinIO, NocoDB, Evolution API y pgAdmin.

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

- Gestioné la virtualización de la división sobre VMware vSphere 5.1, en servidores HP DL380p G8 con almacenamiento SAN HP P2000 G3 MSA iSCSI.
- Administré servidores Linux CentOS y Ubuntu y Windows Server 2003 y 2008 R2 con SQL Server 2008 R2, e instalé los sistemas Western Union de la división.
- Mantuve la red corporativa de transmisión de datos con routers de cinco series Cisco (2811, 1941, 1841, 2600, 1700) y supervisé el tráfico con ManageEngine NetFlow Analyzer.
- Obtuve la máxima calificación en las auditorías de seguridad de la Oficina de Seguridad para las Redes Informáticas (OSRI) en todos los departamentos auditados de la división.
- Diseñé y desarrollé Western Union Statistic, sistema interno de reportes y distribución de ventas en USD (04/2017 – 11/2017, proyecto de Datacimex), con Python, Django y MongoDB.

### Administrador de redes — Dirección Provincial de Salud
Holguín, Cuba · 2009 – 2011

- Administré los servidores Linux y Windows y la red de datos que conectaba los centros de salud de la provincia.

### Analista de sistemas y desarrollador de software — Desoft, sucursal Holguín
Holguín, Cuba · 2007 – 2009

- Desarrollé aplicaciones de escritorio y web en Java/Spring, PHP (Symfony, Drupal, CakePHP) y C#/ASP.NET, con modelado UML.

---

## Proyectos de IA aplicada e inferencia local

Proyectos personales realizados en 2025, documentados en 7 repositorios públicos con arquitectura, instrucciones de ejecución, decisiones de diseño y limitaciones conocidas.

### Pipeline de ingesta documental para RAG — docling-lab · 07/2025–09/2025
Repositorio: [github.com/enaide/docling-lab](https://github.com/enaide/docling-lab)

- Construí una API FastAPI de 13 endpoints para convertir PDF a Markdown e imágenes, generar descripciones de figuras, fragmentar texto y producir embeddings, con 2 colas Celery sobre Redis que separan los trabajos de CPU y GPU.
- Integré Docling, SmolVLM2-2.2B-Instruct y nomic-embed-text-v1.5, con fragmentación por tokens, liberación del modelo de visión tras 600 segundos de inactividad y un lock distribuido que rechaza lotes concurrentes mediante HTTP 409.

### Recuperación aumentada sobre un corpus de código — rag-contextual-retrieval · 06/2025–07/2025
Repositorio: [github.com/enaide/rag-contextual-retrieval](https://github.com/enaide/rag-contextual-retrieval)

- Implementé un almacén vectorial con persistencia y caché de consultas para procesar 90 documentos y 737 fragmentos de código en Rust, C/C++ y Java, con embeddings voyage-2 generados en lotes de 128 fragmentos.
- Preparé un conjunto de evaluación de 248 consultas con documentos y fragmentos dorados, documentando la adaptación del patrón Contextual Retrieval de Anthropic y las métricas pendientes de implementar.

### API de búsqueda híbrida — api-supabase · 06/2025
Repositorio: [github.com/enaide/api-supabase](https://github.com/enaide/api-supabase)

- Desarrollé una API FastAPI de 6 endpoints que combina búsqueda textual y vectorial sobre Supabase mediante Reciprocal Rank Fusion, con embeddings locales de 768 dimensiones generados con Ollama y nomic-embed-text.
- Implementé 2 flujos de búsqueda, por texto y por vector, con healthchecks separados para Supabase y Ollama, identificadores de petición y hasta 3 reintentos con retroceso exponencial.

### Servicio de transcripción en GPU — api-gpu-whisper · 05/2025–06/2025
Repositorio: [github.com/enaide/api-gpu-whisper](https://github.com/enaide/api-gpu-whisper)

- Construí y dockericé un servicio FastAPI de transcripción para 3 formatos de entrada —MP3, WAV y MP4— utilizando faster-whisper sobre CUDA con precisión FP16.
- Automaticé la normalización del audio a WAV mono de 16 kHz con FFmpeg y añadí validaciones de tipo MIME y extensión antes de ejecutar la inferencia.

### Evaluación de pipelines documentales — 3 laboratorios · 07/2025–08/2025
Repositorios: [docling-ocr](https://github.com/enaide/docling-ocr), [docling-translate](https://github.com/enaide/docling-translate) y [docling-vlm-pipe](https://github.com/enaide/docling-vlm-pipe)

- Ejecuté 3 laboratorios de procesamiento documental: conversión OCR y consulta mediante LlamaIndex, traducción elemento a elemento del inglés al alemán conservando tablas e imágenes, y OCR página a página mediante el pipeline VLM de Docling.
- Evalué 2 modelos de visión servidos localmente con Ollama —gemma3:4b y granite3.3— y documenté los artefactos generados, las dependencias no utilizadas y las limitaciones de reproducibilidad.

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

Construí el sitio que publica este CV en HTML, CSS y JavaScript vanilla, sin frameworks ni dependencias en ejecución: Lighthouse 99 en rendimiento móvil y 100 en rendimiento de escritorio, accesibilidad, buenas prácticas y SEO, con CLS 0, verificados en Chromium headless.

---

## Habilidades

- Infraestructura como código: Terraform (1.6+, provider AWS 6.x, backend S3, templatefile, null_resource), Ansible (playbooks, handlers, Vault, idempotencia, ansible-navigator), Vagrant, VirtualBox
- Kubernetes: kubeadm (control-plane y workers), Helm 4 (charts, dependencias, helm-diff), Calico (Tigera operator, VXLAN), minikube, securityContext endurecido, Secrets
- Contenedores: Podman rootless (keep-id, SELinux), Docker, Docker Swarm, Compose (perfiles, healthchecks, userns), Dockerfiles multi-stage, imágenes distroless y scratch, usuarios no root, Dev Containers, Portainer
- AWS: EC2 (Spot, AMI, user_data, IMDSv2), VPC y Security Groups, IAM de mínimo privilegio (roles, instance profiles), S3, SSM Parameter Store, SQS, Amplify
- Linux y sistemas: RHEL 9, Fedora, Amazon Linux 2023, CentOS, Ubuntu; SELinux, firewalld, systemd, Bash; VMware vSphere, SAN iSCSI, Windows Server
- Redes, proxies y TLS: Traefik, Nginx, Apache httpd, PHP-FPM, terminación TLS automática, proxies inversos, balanceo; routers Cisco, NetFlow
- Bases de datos: PostgreSQL, MariaDB/MySQL, Redis, MongoDB, SQL Server, Oracle (administración, certificación de 40 horas)
- IA aplicada e inferencia local: Docling (conversión PDF a Markdown, HybridChunker, exportación de tablas y figuras), LlamaIndex (DoclingReader, VectorStoreIndex), Ollama, Hugging Face, modelos de visión autoalojados (SmolVLM2-2.2B, gemma3, granite-vision), VLM/OCR, CUDA, FP16, faster-whisper (ASR), FFmpeg, embeddings (nomic-embed-text-v1.5, voyage-2)
- Procesamiento asíncrono y búsqueda: Celery (colas por recurso, task routing), Redis (broker, backend, locks distribuidos), búsqueda híbrida con Reciprocal Rank Fusion (RRF) sobre RPC de Supabase, FastAPI (factory, lifespan, middleware), Pydantic
- CI/CD y herramientas: Git, GitHub, Bitbucket, Jenkins, Jira, VS Code
- Tecnologías de desarrollo: Java 17/Spring Boot 3, Node.js 24/Express, Python (Django, FastAPI), Go, C#/.NET, Angular, React, TypeScript, PHP/Laravel, GraphQL

---

## Formación, certificaciones e idiomas

- Administración de bases de datos Oracle (IFCT005PO, 40 horas, presencial) — CAS Training, 07/2026
- Certificado profesional de Google: Automatización de TI con Python (incluye Configuration Management and the Cloud) — Coursera, 2025
- AWS Technical Essentials y Architecting on AWS — formación oficial AWS, Santiago de Chile, 2021
- Ingeniero en Ciencias Informáticas — Universidad de Ciencias Informáticas, La Habana, 2002–2007
- Postgrados de GNU/Linux (2008), Administración de Redes (2008) y Programación Avanzada en Java (2009), evaluados con Excelente — Universidad de Holguín
- Idiomas: Español (nativo) · Inglés (B1, CEFR — comprensión y expresión orales y escritas)
