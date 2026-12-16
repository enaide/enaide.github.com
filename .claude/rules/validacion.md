# Validación de `index.html`

Valida con html-validate antes de cada commit que toque `index.html`. **No instales Node.js** en el sistema: html-validate se ejecuta dentro de un contenedor de Podman definido en `validacion.compose.yaml`, en esta misma carpeta.

## Cómo

Desde la raíz del repositorio:

```bash
podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
podman compose -f .claude/rules/validacion.compose.yaml down   # elimina la red que crea compose
```

- **Aprobado:** html-validate no muestra nada y el comando termina con código 0.
- **Suspendido:** muestra errores o avisos, o el código de salida no es 0. Corrige y vuelve a validar; no hagas commit.
- Anota en `VERIFICACION.md` la versión usada y el resultado.

## Versión

- Está fijada a una versión exacta (`html-validate@10.17.1`) en el `command` del YAML, para que el resultado dependa de tu cambio y no de una versión nueva.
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

Si no está Podman, no se puede descargar la imagen o el paquete, o falla por otra causa ajena a `index.html`: **no lo des por aprobado**. Anótalo como pendiente en `VERIFICACION.md`, con el motivo, y díselo al usuario.
