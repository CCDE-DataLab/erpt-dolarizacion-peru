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

- [ ] Descargar series del BCRP a `data/raw/` con `src/erpt/datos.py`, comprobando que cada columna corresponda a su código
- [ ] Verificar la cobertura del IPM por origen en 2001-2013 y los meses desde 2014 — por asignar
- [ ] Recolectar el IPM por origen desde 2014 (base dic-2013) — por asignar
- [ ] Recolectar el IPM por origen, 1999-2013 (base 1994), usando números índice y no variaciones con un decimal — por asignar
- [ ] Comprobar cada mes contra el IPM general y empalmar las tres bases en dic-1998 y dic-2013 — por asignar
- [ ] Construir la dolarización del crédito a tipo de cambio constante — por asignar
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
