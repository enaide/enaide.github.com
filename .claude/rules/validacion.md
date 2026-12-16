# Validación de `index.html`

Es el paso 3 del orden antes de un commit de `comandos.md`. **No instales Node.js** en el sistema: html-validate se ejecuta dentro de un contenedor de Podman definido en `validacion.compose.yaml`, en esta misma carpeta.

## Requisitos

- Podman en modo rootless.
- Un proveedor de compose: `podman compose` delega en él (en este equipo, `/usr/local/bin/docker-compose`).
- Con docker-compose, el socket de la API de Podman de tu usuario (`systemctl --user enable --now podman.socket`). Si el error dice «failed to connect to the docker API at unix:///run/user/…/podman/podman.sock», falta el fichero del socket: `systemctl --user restart podman.socket`.
- Red: cada ejecución descarga html-validate y la primera también la imagen.

## Cómo

Desde la raíz del repositorio:

```bash
podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
podman compose -f .claude/rules/validacion.compose.yaml down   # elimina la red que crea compose
```

- **Aprobado:** código de salida 0. Con `--max-warnings=0`, html-validate devuelve 1 también cuando solo hay avisos.
- **Suspendido:** cualquier otro código. Si html-validate lista problemas («✖ N problems»), corrígelos y vuelve a validar; no hagas commit. Si no lista ninguno, el fallo es del entorno: sigue «Si no se puede ejecutar».
- Las líneas de compose («Network…», «Container…») y de npm («npm warn…») no son de html-validate y no cuentan.
- Anota en `VERIFICACION.md` la versión usada y el resultado.

## Versión

- html-validate está fijado a una versión exacta (`10.17.1`) en el `command` del YAML; sus reglas de validación son las de esa versión.
- La imagen (`node:22-alpine`) y las dependencias que descarga npx no están fijadas. Si el resultado cambia sin que cambie `index.html`, sospecha de ellas y anótalo en `VERIFICACION.md`.
- `--max-warnings=0` forma parte del criterio: no lo quites.
- Para cambiarla, edita el YAML y esta regla a la vez, y anota el cambio en `VERIFICACION.md`.
- No uses otro validador en su lugar: los resultados no serían comparables.

## Podman rootless y SELinux

El YAML ya está preparado. **No cambies esto:**

- El repositorio se monta en **solo lectura** (`:ro`): el contenedor no puede modificar ningún fichero.
- **Nunca** añadas `z` ni `Z` al volumen: reetiquetan con SELinux todo el repositorio, incluido `.git`, en tu equipo.
- `security_opt: label=disable` permite la lectura sin reetiquetar nada.
- No añadas `userns_mode: keep-id`: npx necesita escribir en el HOME del contenedor. En rootless, el root del contenedor es tu usuario, no root del sistema.

Si alguna vez se reetiquetó el repositorio:

```bash
ls -RaZ . | grep -c container_file_t   # debe dar 0
restorecon -R -F .                     # si no da 0; -F hace falta porque container_file_t es un tipo personalizable
```

## Si no se puede ejecutar

Si falta un requisito, no se puede descargar la imagen o el paquete, o falla por otra causa ajena a `index.html`: **no lo des por aprobado**. Anótalo como pendiente en `VERIFICACION.md`, con el motivo, y díselo al usuario.
