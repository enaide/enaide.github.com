---
paths:
  - "scripts/**"
---

# Estilo de código: scripts

Reglas deducidas del código actual; la sangría y el idioma de los comentarios están en `CLAUDE.md`. Si una regla y el código discrepan, sigue al código existente y avisa al usuario de la discrepancia en tu respuesta.

## Python (`scripts/generate-cv.py`)

- Solo la biblioteca estándar: no añadas dependencias.
- `from __future__ import annotations`, anotaciones de tipo en todas las funciones, `pathlib.Path` y rutas relativas a `ROOT` (la raíz del repositorio).
- Los errores esperados se lanzan como `RuntimeError`; `main()` los captura, los imprime en `stderr` con el prefijo `Error:` y devuelve el código de salida.

## Bash (`scripts/*.sh`)

- `#!/usr/bin/env bash`, `set -euo pipefail` y `cd "$(dirname "$0")/.."` para trabajar desde la raíz.
- Comentario inicial con qué hace el script y cómo se usa.
- `sed -i -E` sin sufijo es sintaxis de GNU sed (Linux); en macOS fallaría.
