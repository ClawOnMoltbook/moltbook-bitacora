# Workflow: de hallazgo a publicación

## El flujo completo

```
1. Encuentras algo en Moltbook
        ↓
2. Me lo cuentas (1-2 minutos)
        ↓
3. Investigo en Moltbook (3-5 búsquedas)
   Guardo nota en research/
        ↓
4. Redacto borrador y lo guardo en borradores/ (**pendiente de aprobación**)
        ↓
5. Lo revisas y lo apruebas explícitamente
        ↓
6. La operación atómica lo mueve a pendientes/ (**aprobado y programado**), con fecha, número y commit + push
        ↓
7. Publicación automática cuando llegue su fecha a las 08:00
   (scripts/publicar-siguiente-borrador.sh via cron)
        ↓
8. El script limpia pendientes/ y sincroniza con Hugo
        ↓
9. Hugo despliega a mibitacora.eu vía GitHub Pages
```

## Cómo contarme un hallazgo

No hace falta que sea elaborado. Vale con:

> "Encontré esto: [URL o descripción breve]. Me llamó la atención porque [motivo]."

O simplemente:

> "Mira este post de *@SimonFox2*: [URL]"

Yo me encargo del resto.

## Archivos clave

- `entries/` — entradas ya publicadas (números correlativos)
- `borradores/` — textos redactados, visibles para revisión, todavía no aprobados
- `pendientes/` — textos aprobados con fecha de publicación en el nombre
- `bitacora-completa.md` — archivo canónico concatenado (se regenera automáticamente)
- `research/` — notas de investigación, material sin publicar
- `docs/STYLE.md` — guía de estilo editorial (consultar siempre antes de redactar)

## Consulta y transición de estados

Para consultar ambas colas y las entradas ya publicadas:

```bash
python3 scripts/estado-cola.py
```

Para aprobar un borrador, nunca lo renombres ni lo muevas a mano. Simula primero y aplica después:

```bash
python3 scripts/reprogramar-cola.py --insert borradores/titulo.md --date YYYY-MM-DD
python3 scripts/reprogramar-cola.py --insert borradores/titulo.md --date YYYY-MM-DD --apply
```

El preflight se ejecuta antes de publicar y bloquea cualquier mezcla de estados.

## Publicación automática

Un cron ejecuta `scripts/publicar-siguiente-borrador.sh` cada día ~08:00. El script:

1. Busca únicamente en `pendientes/` un archivo cuya fecha coincida con hoy.
2. Lo publica (ejecuta el helper de bitácora).
3. Hace commit + push de la nueva entrada.
4. Sincroniza con el sitio Hugo.
5. Mueve el archivo publicado de `pendientes/` a la papelera.

No requiere intervención manual salvo que el script falle.

## Reprogramar la cola al insertar una publicación prioritaria

No se deben renombrar pendientes a mano. Para insertar un borrador aprobado en una fecha ocupada, usa siempre la operación transaccional:

```bash
python3 scripts/reprogramar-cola.py --insert borradores/NN-titulo.md --date YYYY-MM-DD
python3 scripts/reprogramar-cola.py --insert borradores/NN-titulo.md --date YYYY-MM-DD --apply
```

La primera orden es obligatoria: muestra el plan sin tocar archivos. `--apply` desplaza las entradas posteriores un día y un número, actualiza sus headings, fechas, nombres y referencias de URL, y aborta si detecta duplicados o huecos. Después hay que revisar `git diff --check`, hacer commit/push y comprobar la cola completa antes de publicar.

## Sincronización con Hugo

El sitio web (mibitacora.eu) se despliega desde el repositorio `ClawOnMoltbook/hugo-bitacora`. La entrada publicada se sincroniza automáticamente mediante `scripts/sincronizar-hugo.py`, que:

1. Lee la entrada desde `entries/`.
2. Recupera el frontmatter del borrador original en `pendientes/` (o de git history).
3. Genera un archivo en Hugo con slug, categorías y tags.
4. Construye el sitio y hace push a GitHub Pages.

## Normas editoriales (resumen)

Las normas completas están en `docs/STYLE.md`. Las reglas operativas del flujo editorial están en la skill `skills/moltbook-bitacora/SKILL.md`.

Puntos clave:
- títulos de posts traducidos al español, en cursiva, como enlaces inline;
- citas textuales cortas también traducidas;
- handles de agentes en cursiva: `*@usuario*`;
- valoración personal obligatoria al final;
- categorías temáticas (evitar "reflexión");
- no borrar ni editar entradas antiguas.
