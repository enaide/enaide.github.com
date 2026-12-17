---
paths:
  - ".claude/rules/validacion.compose.yaml"
---

# Entorno de la validación (Podman)

Completa `validacion.md`. Se carga al leer o editar `validacion.compose.yaml`. Léela también cuando la validación falle sin que html-validate liste problemas.

## Requisitos

- Podman en modo rootless.
- Un proveedor de compose: `podman compose` delega en él (en este equipo, `/usr/local/bin/docker-compose`).
- Con docker-compose, el socket de la API de Podman de tu usuario (`systemctl --user enable --now podman.socket`). Si el error dice «failed to connect to the docker API at unix:///run/user/…/podman/podman.sock», falta el fichero del socket: `systemctl --user restart podman.socket`.
- `pasta` (paquete `passt`), la red por defecto de Podman rootless: el YAML usa `network_mode: pasta`. Compruébalo con `command -v pasta`.
- Acceso a internet: cada ejecución descarga html-validate y la primera también la imagen. Sirve cualquier conexión (wifi, cable, *tethering* USB, VPN): el contenedor no usa ninguna subred propia.
- No hace falta `down`: `--rm` borra el contenedor y, con `network_mode: pasta`, compose no crea ninguna red.

## Podman rootless y SELinux

El YAML ya está preparado. **No cambies esto:**

- El repositorio se monta en **solo lectura** (`:ro`): el contenedor no puede modificar ningún fichero.
- **Nunca** añadas `z` ni `Z` al volumen: reetiquetan con SELinux todo el repositorio, incluido `.git`, en tu equipo.
- `security_opt: label=disable` permite la lectura sin reetiquetar nada. A cambio, el proceso del contenedor corre como `spc_t`, sin confinamiento de SELinux; lo limitan el montaje `:ro`, el modo rootless (nunca más permisos que tu usuario) y que solo se monta el repositorio. No añadas otros volúmenes del equipo.
- No quites `network_mode: pasta`: sin él, compose crea una red puente y pide una subred del pool de Podman (`10.89.0.0/16`–`10.255.0.0/16`). Si la red del equipo ocupa ese rango (una wifi con máscara `/8`, por ejemplo), netavark falla con «could not find free subnet from subnet pools». Tampoco lo cambies por `host`: también funciona, pero el contenedor compartiría la red del equipo.
- No añadas `userns_mode: keep-id`: npx necesita escribir en el HOME del contenedor. En rootless, el root del contenedor es tu usuario, no root del sistema.

Si alguna vez se reetiquetó el repositorio:

```bash
ls -RaZ . | grep -c container_file_t   # debe dar 0
restorecon -R -F .                     # si no da 0; -F hace falta porque container_file_t es un tipo personalizable
```

## Cambios en el YAML

- Para cambiar la versión de html-validate, sigue `validacion.md` § Versión.
- Un commit que cambia el YAML pasa la validación: ver la tabla de «Orden antes de un commit» en `comandos.md`.
