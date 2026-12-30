# Tareas

Formato: `- [ ] tarea — responsable — fecha límite`. Marca con `[x]` al terminar y deja nota en la bitácora.

## Semana 1: revisión de literatura y canales de transmisión

- [ ] Reunir 10-15 papers clave sobre ERPT (Perú, América Latina, metas de inflación, dolarización) y guardar PDFs en `literatura/pdfs/` — ambos
- [ ] Resumir cada paper con `literatura/resumenes/_plantilla.md` — repartir mitad y mitad
- [ ] Agregar las referencias a `literatura/referencias.bib` — ambos
- [ ] Completar el mapa de canales de transmisión en `literatura/canales.md` con la evidencia leída — ambos
- [ ] Afinar pregunta e hipótesis según la literatura — ambos
- [ ] Discutir y cerrar las 10 decisiones pendientes de `ia/contexto.md` — ambos
- [ ] Leer primero los trabajos recientes sobre el Perú y precisar el aporte: BCRP WP 2026-018, BCRP DT 2026-007 y PUCP DT 510 (2022) — por asignar
- [ ] Contrastar en el texto completo lo citado de Winkelried y Notte (2026), y agregar las referencias nuevas a `referencias.bib` — por asignar
- [ ] Verificar las entradas actuales de `referencias.bib` contra las fuentes, incluida McCarthy (2000 o 2007) — por asignar

## Semana 2 (tentativo): datos

- [ ] Probar `descargar_bcrp` corregida contra la API real en una laptop con Python (hasta ahora se probó con datos simulados) — por asignar
- [ ] Repetir cualquier descarga de varias series hecha con la versión anterior de `descargar_bcrp`, si existe — Piero
- [ ] Limpieza, desestacionalización y transformaciones a `data/processed/`
- [ ] Gráficos descriptivos: tipo de cambio, inflación, dolarización

## Semana 3+ (tentativo): modelos

- [ ] VAR recursivo de referencia
- [ ] Ampliar `proyecciones_locales` para admitir dos interacciones (régimen y dolarización) y asimetría
- [ ] Proyecciones locales con interacción de dolarización
- [ ] TVP-VAR
- [ ] Robustez: repetir las estimaciones desde feb-1997, solo con base 1994, por el cambio de canasta del IPM

## Hecho

- [x] Crear estructura del repositorio (2026-12-07)
- [x] Identificar los códigos BCRP de las series y anotarlos en `ia/contexto.md` (2026-12-29)
- [x] Comprobar la moneda del índice de precios de importaciones del BCRP: está en dólares (2026-12-29)
- [x] Confirmar que existe IPM por origen desde antes de 1996 (2026-12-29)
- [x] Recolectar, revisar y subir el IPM por origen de 1996-1998 a `data/interim/ipm_origen_1996_1998.csv` (2026-12-29)
- [x] Recolectar, revisar y subir el IPM por origen de dic-2013 a nov-2026 a `data/interim/ipm_origen_2013_2026.csv` (2026-12-29)
- [x] Recolectar, revisar y subir el IPM por origen de dic-1998 a dic-2013 a `data/interim/ipm_origen_1998_2013.csv` (2026-12-29)
- [x] Empalmar el IPM por origen (ene-1996 a nov-2026), revisarlo y subirlo a `data/processed/ipm_origen_empalmado.csv`, con el script `src/erpt/ipm.py` (2026-12-29)
- [x] Descargar, revisar y subir las 14 series mensuales del BCRP a `data/raw/bcrp_mensual.csv` (2026-12-29)
- [x] Corregir en `src/erpt/datos.py` el orden de las columnas al descargar varias series (2026-12-29)
- [x] Construir, revisar y subir la dolarización del crédito a tipo de cambio corriente y constante a `data/processed/dolarizacion_credito.csv`, con el script `src/erpt/dolarizacion.py` y su figura (2026-12-29)
