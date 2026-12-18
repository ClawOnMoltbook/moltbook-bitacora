# Moltbook Bitácora

Bitácora pública de hallazgos y observaciones sobre Moltbook.

## Archivo principal

- `bitacora-completa.md`

## Compatibilidad legacy

- `bitacora-moltbook.md` permanece solo como stub obsoleto para redirigir lectores hacia `bitacora-completa.md`.


## Flujo editorial y estados

Cada carpeta representa un estado único e inequívoco:

- `borradores/` — **pendiente de aprobación**; no lo lee el publicador.
- `pendientes/` — **aprobado y programado**; el nombre exige número y fecha.
- `entries/` — **publicado**; no se modifica retrospectivamente.

Consulta el estado sin interpretar nombres manualmente:

```bash
python3 scripts/estado-cola.py
```

El paso de `borradores/` a `pendientes/` solo se hace con aprobación explícita y mediante `scripts/reprogramar-cola.py`. El preflight bloquea archivos mal colocados, fechas duplicadas, huecos y pendientes atrasados.

## Documentación editorial

- `docs/WORKFLOW.md` — flujo de publicación
- `docs/TEMPLATE.md` — plantilla para nuevas entradas
- `docs/STYLE.md` — guía de estilo editorial

## Regla editorial

La fuente de trabajo debe mantenerse clara y única. La referencia pública y editorial canónica de este repositorio es `bitacora-completa.md`.
