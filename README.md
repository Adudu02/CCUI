# CCUI

Selector local de proyectos y conversaciones de Codex para terminal.

## Instalación rápida

Desde esta carpeta:

```bash
bash install.sh
source ~/.bashrc
```

Después:

```bash
cx
```

Si el proyecto se clona en otra máquina, el mismo instalador funciona desde su nueva ubicación:

```bash
bash /ruta/CCUI/install.sh
```

El instalador copia `cx` a `~/.local/bin/cx` y añade el wrapper marcado a la configuración del shell. Es idempotente y no modifica `~/.codex`.

## Comandos

```text
cx                    Proyecto → conversación → resume
cx --all              Seleccionar cualquier conversación
cx --last             Proyecto → conversación más reciente
cx --project          Proyecto → nueva sesión Codex
cx --help             Ayuda
```

En los selectores, `←` vuelve y refresca el inventario; `→` avanza usando sesiones recién leídas. Enter conserva la selección normal; Esc y Ctrl-C cancelan.

Las sesiones bloqueadas por otra instancia aparecen como `[active]`; `cx` no fuerza `resume` ni elimina locks.

## Datos

`cx` lee las sesiones `~/.codex/sessions/**/rollout-*.jsonl` en una sola pasada por archivo. También lee en modo solo lectura:

- `~/.codex/session_index.jsonl` para títulos verificados (`id`/`thread_name`);
- `.codex-global-state.json` para títulos y asignaciones de proyectos Desktop;
- `state_5.sqlite` para metadatos de respaldo.

Las asignaciones Desktop `thread-project-assignments` → `local-projects.rootPaths` permiten resolver sesiones antiguas hacia el proyecto actual sin reescribir históricos. Los prompts internos no se usan como títulos.

## Migración de rutas

Si las sesiones conservan una ruta de home anterior, define un remap explícito antes de ejecutar `cx`:

```bash
export CX_HOME_REMAP=/home/usuario-anterior:/home/usuario-actual
```

El remap solo se usa cuando la ruta original ya no existe y la ruta equivalente bajo el nuevo home sí existe. No modifica los históricos de Codex.

## Seguridad

El programa no borra, mueve ni edita archivos de Codex. Solo modifica `~/.local/bin/cx` y el bloque marcado del archivo de configuración del shell durante la instalación.
