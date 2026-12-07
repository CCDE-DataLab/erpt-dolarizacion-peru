# AGENTS.md: instrucciones para agentes de IA (mismo contenido que CLAUDE.md)

Este es un proyecto académico de economía sobre **traspaso cambiario (ERPT) en el Perú** bajo metas de inflación
y dolarización parcial. Todo el trabajo y la documentación se escriben **en español**.

## Antes de trabajar (obligatorio)

1. Lee `ia/contexto.md` (pregunta, hipótesis, decisiones tomadas).
2. Lee `ia/tareas.md` (qué toca esta semana y quién lo hace).
3. Lee la **última entrada** de `ia/bitacora/` (orden alfabético = orden cronológico).
4. Si vas a usar términos técnicos, revisa `ia/glosario.md` para ser consistente.

## Al terminar una sesión (obligatorio)

1. Crea una entrada nueva en `ia/bitacora/AAAA-MM-DD_autor.md` usando `ia/bitacora/_plantilla.md`
   (si ya existe una del mismo día y autor, agrégale una sección).
2. Actualiza `ia/tareas.md`: marca lo hecho `[x]`, añade tareas nuevas y pendientes.
3. Si aprendiste un término nuevo, agrégalo a `ia/glosario.md`.

## Literatura

- Cada paper resumido va en `literatura/resumenes/apellido_año.md` usando **exactamente** `literatura/resumenes/_plantilla.md`.
- Agrega la referencia en formato BibTeX a `literatura/referencias.bib` (clave `apellidoAÑO`).
- Si el paper aporta a un canal de transmisión, actualiza `literatura/canales.md`.
- No inventes citas, cifras ni resultados. Si no se puede verificar, escribe "por verificar".

## Código y datos

- Código reutilizable en `src/erpt/`; exploración en `notebooks/` (numerados `01_`, `02_`, ...).
- Nunca modifiques archivos en `data/raw/`: los datos limpios van a `data/interim/` o `data/processed/`.
- Las figuras y tablas finales se guardan en `resultados/` desde el código, no a mano.
- Documenta los códigos de series del BCRP que uses en `ia/contexto.md` (sección Datos).
