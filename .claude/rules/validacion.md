# Validación de `index.html`

Es el paso 3 de «Orden antes de un commit» (`comandos.md`). **No instales Node.js** en el sistema: html-validate se ejecuta dentro de un contenedor de Podman definido en `validacion.compose.yaml`, en esta misma carpeta. Los requisitos del equipo, la configuración del contenedor (SELinux, red) y los errores de entorno están en `validacion-entorno.md`.

## Cómo

Desde la raíz del repositorio:

```bash
podman compose -f .claude/rules/validacion.compose.yaml run --rm html-validate
```

## Resultado

- Las líneas de compose («>>>> Executing external compose provider…», «Container…») y de npm («npm warn…», «npm notice…») no son de html-validate y no cuentan.
- **Aprobado:** código de salida 0. Con `--max-warnings=0`, html-validate devuelve 1 también cuando solo hay avisos.
- **Suspendido:** código distinto de 0 y html-validate lista problemas («✖ N problems»). Corrígelos y vuelve a validar; no hagas commit.
- **Fallo del entorno:** código distinto de 0 sin ningún problema listado. Lee `validacion-entorno.md`, aplica la solución del error que coincida y vuelve a validar. Si ninguno coincide o la solución no funciona, sigue «Si no se puede ejecutar».
- Anota en `VERIFICACION.md` la versión usada y el resultado.

## Versión

- html-validate está fijado a una versión exacta (`10.17.1`) en el `command` del YAML; sus reglas de validación son las de esa versión.
- La imagen (`node:22-alpine`) y las dependencias que descarga npx no están fijadas. Si el resultado cambia sin que cambie `index.html`, sospecha de ellas y anótalo en `VERIFICACION.md`.
- `--max-warnings=0` forma parte del criterio: no lo quites.
- Para cambiar la versión, edita el YAML y esta regla a la vez, y anota el cambio en `VERIFICACION.md`.
- No uses otro validador en su lugar: los resultados no serían comparables.

## Si no se puede ejecutar

Si falta un requisito, no se puede descargar la imagen o el paquete, o falla por otra causa ajena a `index.html`: **no lo des por aprobado**. Anótalo como pendiente en `VERIFICACION.md`, con el motivo, y díselo al usuario.
