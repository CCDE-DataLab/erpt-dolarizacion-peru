# Contexto del proyecto

> Documento vivo. Resume lo que cualquier persona o IA debe saber antes de trabajar. Actualízalo cuando se tome una decisión.

## Tema

Traspaso del tipo de cambio a precios (*Exchange Rate Pass-Through*, ERPT) en el Perú, comparando el periodo
previo y posterior a la adopción de **metas explícitas de inflación** (BCRP, enero 2002) y considerando el rol de la
**dolarización parcial** (financiera y de precios).

## Pregunta de investigación

¿Cómo ha evolucionado el ERPT en el Perú bajo metas de inflación y qué papel juega la dolarización en su magnitud?

## Hipótesis

- **H1:** El ERPT a precios al consumidor cayó tras 2002 (anclaje de expectativas, credibilidad).
- **H2:** El ERPT es mayor cuando la dolarización financiera es alta (hojas de balance, precios en dólares).
- **H3:** El ERPT es asimétrico y no lineal (depreciaciones grandes > apreciaciones).

## Metodología prevista

| Método | Para qué | Referencia base |
|---|---|---|
| TVP-VAR con volatilidad estocástica | ERPT variable en el tiempo | Primiceri (2005); Nakajima (2011) |
| Proyecciones locales (LP) | Respuestas al impulso robustas, interacción con dolarización y estados | Jordà (2005) |
| VAR recursivo (benchmark) | Cadena de distribución de precios: importados → mayoristas → consumidor | McCarthy (2000) |

## Datos (BCRP / INEI)

Códigos, unidades y cobertura consultados en BCRPData el 2026-12-29.

| Variable | Fuente | Código BCRP | Unidad | Cobertura | Estado |
|---|---|---|---|---|---|
| Tipo de cambio interbancario, promedio del periodo | BCRP | `PN01207PM` | S/ por US$ | ene-1995 a nov-2026 | verificado |
| Tipo de cambio interbancario, fin de periodo | BCRP | `PN01216PM` | S/ por US$ | ene-1995 a nov-2026 | verificado |
| IPC Lima Metropolitana | BCRP/INEI | `PN38705PM` | índice dic-2021 = 100 | ene-1991 a nov-2026 | verificado |
| IPC subyacente | BCRP | `PN38708PM` | índice dic-2021 = 100 | ene-1992 a nov-2026 | verificado |
| IPM general | BCRP/INEI | `PN01286PM` | var. % mensual | feb-1992 a nov-2026 | verificado; solo para control de calidad |
| IPM de productos importados (en soles) | INEI | no está en BCRPData | índice (bases 1990, 1994 y dic-2013) | desde ene-1992; ver "Cobertura del IPM por origen" | listo, ene-1996 a nov-2026, en `data/processed/ipm_origen_empalmado.csv` |
| IPM de productos nacionales | INEI | no está en BCRPData | índice (bases 1990, 1994 y dic-2013) | desde ene-1992; ver "Cobertura del IPM por origen" | listo, ene-1996 a nov-2026, en `data/processed/ipm_origen_empalmado.csv` |
| Índice de precios de importaciones, **en dólares** | BCRP | `PN38919BM` | índice 2007 = 100 | ene-1996 a oct-2026 | verificado; control de precios externos |
| Dolarización del crédito, tipo de cambio corriente | BCRP | `PN00511MM` | % | ene-1992 a nov-2026 | verificado |
| Crédito en moneda nacional | BCRP | `PN00496MM` | millones S/ | usada desde ene-1996 | verificado |
| Crédito total a tipo de cambio constante | BCRP | `PN00505MM` | millones S/ | usada desde ene-1996 | verificado |
| Dolarización del crédito, tipo de cambio constante | cálculo propio con BCRP | `PN00496MM` y `PN00505MM` | % | ene-1995 a nov-2026 | listo, en `data/processed/dolarizacion_credito.csv` |
| Dolarización de la liquidez, tipo de cambio corriente | BCRP | `PN00025MM` | % | ene-1992 a nov-2026 | verificado |
| Tasa interbancaria en soles | BCRP | `PN07819NM` | % anual | oct-1995 a nov-2026 | verificado |
| Tasa de referencia | BCRP | `PD04722MM` | % anual | sep-2003 a dic-2026 | verificado |
| PBI mensual | BCRP/INEI | `PN01770AM` | índice 2007 = 100 | ene-1994 a oct-2026 | verificado |
| PBI mensual desestacionalizado | BCRP | `PN01773AM` | índice 2007 = 100 | ene-2003 a oct-2026 | verificado |

Catálogo: https://estadisticas.bcrp.gob.pe/estadisticas/series/

**Datos descargados:** `data/raw/bcrp_mensual.csv` reúne las 14 series del BCRP de esta tabla, de ene-1995 a nov-2026, con los valores tal como los entrega la API el 2026-12-29 (una columna por código; vacío = sin dato).

### Advertencias sobre los datos

- **Orden de las series en la API del BCRP.** Si se piden varios códigos juntos, la API los devuelve en orden alfabético, no en el orden pedido. Hasta el 2026-12-29, `descargar_bcrp` no lo tenía en cuenta y podía rotular mal las columnas; ahora consulta cada código por separado. Si se descargaron varias series juntas con la versión anterior, hay que repetir la descarga.
- **Precios de importaciones.** `PN38919BM` está en dólares: valor FOB en US$ (`PN38718BM`) entre volumen (`PN38728BM`) reproduce su
  variación a 12 meses en 1997-2026 (358 meses; error medio 0.05 puntos; correlación 0.9998). En soles, el error medio es 5.24 puntos.
  No multiplicarlo por el tipo de cambio para medir la primera etapa: eso acerca el traspaso a 100% por construcción.
- **IPM general.** Mezcla bienes nacionales e importados (75.92% y 24.08% de la canasta, base dic-2013; 78.33% y 21.67%, base 1994; 91.45% y 8.55%, base 1990, calculado).
  Usarlo después del IPM importado contaría dos veces los importados. BCRPData solo publica sus variaciones; al encadenarlas se
  recupera el índice oficial (dic-2021: 125.434, igual al que publica SUNAT).
- **Cambio de canasta del IPM.** El peso de los importados pasa de 8.55% (base 1990) a 21.67% (base 1994). El empalme iguala niveles, no composición:
  con el empalme en dic-1998, el cambio cae en ene-1999, antes de las metas de inflación, y podría confundirse con un cambio en el ERPT.
- **Redondeo del IPM por origen.** Los cuadros de variaciones de 1997-2000 tienen un solo decimal. Preferir los números índice y usar las variaciones solo como control.
- **Dolarización.** `PN00511MM` usa el tipo de cambio corriente. En octubre de 2021 bajó 0.82 puntos, pero solo 0.15 a tipo de cambio constante.
  Versión constante: `100 × (1 − PN00496MM / PN00505MM)`.
  Serie: `data/processed/dolarizacion_credito.csv` (corriente y constante, 383 meses). Se genera con `python -m src.erpt.dolarizacion`, que también dibuja la figura en `resultados/figuras/`.
- **Base de la dolarización constante.** El BCRP usa un solo tipo de cambio para toda la serie, cerca de 3.36 soles por dólar (fin de dic-2025), despejado de los datos. El nivel depende de esa base: ene-1996 es 78% con 3.36 y sería 71% con 2.35. La trayectoria casi no cambia (correlación de 0.998). Indicar la base en el paper.
- **Actualización de la dolarización.** El BCRP renueva esa base cada año y recalcula la serie. Descargar siempre juntas `PN00496MM` y `PN00505MM`; el script se detiene si no son coherentes.
- **Tasa de referencia y PBI desestacionalizado.** Empiezan en 2003: no sirven para comparar con el periodo previo a 2002.

### Construcción de los precios mayoristas

1. Recolectar del INEI el IPM de origen nacional y el de origen importado, sin modificarlos, en `data/raw/`.
2. Empalmar las tres bases (1990, 1994 y dic-2013): multiplicar la serie antigua por (índice nuevo / índice antiguo) en un mes común. Conserva las variaciones de cada tramo. Meses de empalme: **dic-1998** (base 1990 a 1994) y **dic-2013** (base 1994 a dic-2013). El INEI usó la base 1990 hasta dic-1998 y la 1994 desde ene-1999. Índices de dic-1998 con base 1994: nacional 142.55, importado 138.88, general 141.76.
3. Comprobar cada mes contra el IPM general de la misma base: `w_nac × nacional + w_imp × importado ≈ general`. Pesos: 0.9145 y 0.0855 (1990, calculados); 0.7833 y 0.2167 (1994); 0.7592 y 0.2408 (dic-2013).
4. Transformar a log × 100 (proyecciones locales) o a variación mensual (VAR).
5. Cadena: tipo de cambio → IPM importado → IPM nacional → IPC.

Si solo se consigue el IPM importado, despejar el nacional con la fórmula del paso 3 y los pesos de cada base.

### Cobertura del IPM por origen

Revisado el 2026-12-29. No se encontró una descarga única: la serie se arma con boletines del INEI.

| Periodo | Qué hay | Precisión | Estado |
|---|---|---|---|
| ene-1992 a may-1997 | índice general y sectores por origen, sin total por origen (base 1990) | 4 decimales | verificado (LIB0170) |
| mar-1996 a dic-1998 | índices de productos nacionales e importados (base 1990) | 4 decimales | verificado (Lib0135 y Lib0144) |
| ene-1995 a dic-1998 | índice general (base 1990) | 6 decimales | verificado (Lib0144) |
| dic-1998 a set-1999 | índices por origen (base 1994) | 2 decimales | recolectado y verificado (Lib0145 a Lib0153) |
| feb-1997 a dic-2000 | variaciones por origen (base 1994); índices de nov-2000 y dic-2000 en otro cuadro | 1 decimal; índices con 2 | verificado en boletines de feb-1999 y dic-2000 |
| oct-1999 a dic-2013 | índices por origen (base 1994) | 4 decimales | recolectado y verificado (11 boletines) |
| dic-2013 a nov-2026 | índices por origen (base dic-2013) | 4 decimales | recolectado y verificado (8 boletines) |

- **Ene-1996 y feb-1996:** el total por origen se calcula con los sectores. Importado = 0.08934 × agropecuario + 0.91066 × manufactura (pesos despejados de meses publicados). El nacional se despeja del índice general. El método reproduce los índices publicados de mar-1996.
- **Control:** en ene-2025, 0.7592 × 134.8218 + 0.2408 × 119.5515 = 131.145, frente a un índice general de 131.1445.
- **Archivos:** `data/interim/ipm_origen_1996_1998.csv` (base 1990; ene-1996 y feb-1996 calculados), `data/interim/ipm_origen_1998_2013.csv` (base 1994, todo publicado) y `data/interim/ipm_origen_2013_2026.csv` (base dic-2013, todo publicado). Cada fila incluye su fuente y el control contra el IPM general.
- **Serie para estimar:** `data/processed/ipm_origen_empalmado.csv` (371 meses, ene-1996 a nov-2026, dic-2013 = 100). Se genera con `python -m src.erpt.ipm` desde la raíz del repositorio, que también dibuja la figura en `resultados/figuras/`. El empalme no cambia las variaciones mensuales.
- **Mes atípico:** en feb-1999 el IPM importado sube 3.8%, la mayor variación de la serie. Es un dato publicado con base 1994, no un efecto del empalme.
- **Empalme de 2013:** el INEI publicó feb-2012 a dic-2013 recalculado con la base dic-2013. Reescalar la base 1994 para que dic-2013 = 100 reproduce esos 23 meses (diferencia máxima menor que 0.0001).

Fuentes: [LIB0170, 1992-1997](http://proyectos.inei.gob.pe/web/biblioineipub/bancopub/Est/LIB0170/N105/iecss021.htm) ·
Lib0135: [nacionales](http://proyectos.inei.gob.pe/web/biblioineipub/bancopub/Est/Lib0135/ipm22.htm) e [importados](http://proyectos.inei.gob.pe/web/biblioineipub/bancopub/Est/Lib0135/ipm23.htm) ·
Lib0144: [general](http://proyectos.inei.gob.pe/web/biblioineipub/bancopub/Est/Lib0144/ipm17.htm), [nacionales](http://proyectos.inei.gob.pe/web/biblioineipub/bancopub/Est/Lib0144/ipm22.htm) e [importados](http://proyectos.inei.gob.pe/web/biblioineipub/bancopub/Est/Lib0144/ipm23.htm) ·
[Lib0145, dic-1998 con base 1994](http://proyectos.inei.gob.pe/web/biblioineipub/bancopub/Est/Lib0145/ipm27.htm) ·
Lib0146: [nacionales](http://proyectos.inei.gob.pe/web/biblioineipub/bancopub/Est/Lib0146/ipm22.htm) e [importados](http://proyectos.inei.gob.pe/web/biblioineipub/bancopub/Est/Lib0146/ipm23.htm) ·
[Boletín dic-2000](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib0401/Libro.pdf) ·
[Boletín ene-2025](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1728/Libro58.pdf)

## Decisiones tomadas

- 2026-12-07: Se crea la estructura del repositorio. Idioma del proyecto: español.
- 2026-12-29 (Topacio; por conversar con Piero): los precios de importación de la primera etapa se miden con el IPM de productos importados del INEI, en soles. El índice del BCRP en dólares queda como control de precios externos.
- 2026-12-29 (Topacio; por conversar con Piero): los precios al por mayor se miden con el IPM de productos nacionales, para no contar dos veces los importados.
- 2026-12-29 (Topacio; por conversar con Piero): los tramos del IPM por origen se empalman en dic-1998 y dic-2013.

## Decisiones pendientes (para discutir con Piero)

Propuestas, no acuerdos. Al decidir cada punto, pasarlo a "Decisiones tomadas" con la fecha. Los resultados de otros estudios se leyeron en extractos: por verificar en el texto completo.

### 1. Precios de importación y al por mayor

- **Qué se decide:** ratificar el uso del IPM importado y el IPM nacional del INEI.
- **Por qué importa:** define las dos primeras etapas del traspaso. El índice del BCRP está en dólares y el IPM general incluye importados.
- **Propuesta:** ratificar. Winkelried también usa los índices mayoristas del INEI por origen.
- **Riesgo:** hay datos desde antes de 1996, sin vacíos hasta nov-2026. La canasta, sin embargo, cambia en ene-1999 con el empalme elegido.

### 2. Qué dolarización usar

- **Qué se decide:** crédito o depósitos/liquidez.
- **Por qué importa:** miden canales distintos. El crédito capta deudas en dólares (hojas de balance), con efecto ambiguo sobre el ERPT según `literatura/canales.md`. Los depósitos captan en qué moneda se ahorra.
- **Propuesta:** crédito como medida principal, porque H2 menciona hojas de balance, y liquidez como robustez.
- **A considerar:** Notte (2026), para América Latina, usa depósitos. Además, H2 menciona "precios en dólares", que ninguna de las dos mide. Posible indicador: `PN40410PM` (IPC de rubros vinculados a tipo de cambio, IPM y cotizaciones, desde ene-2001).

### 3. Dolarización a tipo de cambio corriente o constante

- **Qué se decide:** con qué tipo de cambio se valoran los saldos en dólares.
- **Por qué importa:** a tipo de cambio corriente, una depreciación sube el coeficiente aunque nadie pida más crédito en dólares, y la variable que explica el ERPT contendría el propio choque. Entre dic-2012 y dic-2015 el coeficiente corriente bajó 12 puntos (42.5% a 30.3%) y el constante 19 (49.3% a 30.0%).
- **Propuesta:** tipo de cambio constante, rezagado un mes (`src/erpt/modelos.py` ya rezaga la interacción). Reportar el corriente como robustez.

### 4. Cómo medir H1

- **Qué se decide:** si H1 se prueba solo con el corte de enero de 2002 o también con el nivel de inflación.
- **Por qué importa:** Winkelried encuentra que el traspaso ya había bajado antes de 2002 y lo atribuye a la inflación baja. Con un solo corte se podría atribuir a las metas algo que ocurrió antes.
- **Propuesta:** mantener el corte de 2002 como prueba principal y añadir (a) la inflación rezagada como interacción alternativa y (b) fechas de corte alternativas. Si se confirma, reformular H1 en términos de entorno de inflación baja.

### 5. Cómo separar H1 de H2

- **Qué se decide:** estimar las hipótesis juntas o por separado.
- **Por qué importa:** la dolarización del crédito (constante) estuvo casi fija antes de 2002 (78%-82%) y bajó de 78% a cerca de 20% después. Su correlación con el tiempo es -0.98 y con el régimen de metas, -0.66. Una comparación antes/después no distingue cuál de las dos redujo el ERPT.
- **Propuesta:** incluir a la vez las interacciones del choque con el régimen y con la dolarización, y repetir la prueba de H2 solo con datos desde 2002. Requiere ampliar `proyecciones_locales`, que hoy admite una sola interacción.
- **Límite:** desde 2002 la dolarización sigue casi una tendencia, así que puede captar otros cambios graduales, como la credibilidad. Hay que decirlo en el paper.

### 6. Qué se entiende por choque cambiario

- **Qué se decide:** cómo identificar movimientos del tipo de cambio que no sean respuesta a otras variables.
- **Por qué importa:** el tipo de cambio reacciona a precios externos, tasas y a la intervención del BCRP. Usar su variación directa puede confundir el traspaso con esas causas. `proyecciones_locales` toma como choque la columna que se le entregue.
- **Propuesta:** como base, el choque del VAR recursivo (precios externos → actividad → tipo de cambio → IPM importado → IPM nacional → IPC). Como robustez, la variación del tipo de cambio con controles de precios externos y tasa interbancaria.

### 7. Periodo de estimación

- **Qué se decide:** fecha de inicio de la muestra.
- **Por qué importa:** empezar en 2003, como el ejemplo del README, impide probar H1. Con las series actuales el inicio común es ene-1996 y deja 72 meses antes de las metas.
- **Pregunta adicional:** empezar en ene-1996 o en feb-1997, cuando ya hay variaciones del IPM por origen con base 1994 y se puede evitar el cambio de canasta usando solo esa base.
- **Propuesta:** ene-1996 a la última fecha común como muestra principal y desde feb-1997, solo con base 1994, como robustez, con la tasa interbancaria en lugar de la de referencia. Revisar los meses atípicos (p. ej., 2008-2009 y 2020-2021).

### 8. Actividad económica

- **Qué se decide:** qué variable de actividad usar y cómo desestacionalizarla.
- **Por qué importa:** la serie desestacionalizada del BCRP empieza en 2003. Unirla con otra ajustada de distinto modo crearía un quiebre artificial cerca del cambio de régimen.
- **Propuesta:** desestacionalizar `PN01770AM` completa con un solo método (X-13 o STL) y comparar con `PN01773AM` desde 2003.

### 9. Aporte del proyecto

- **Qué se decide:** en qué se diferencia de trabajos recientes sobre el Perú.
- **Por qué importa:** hay un documento de trabajo del BCRP (WP 2026-018) con TVP-VAR para 1996-2024, otro (DT 2026-007) sobre asimetrías y uno de la PUCP (DT 510, 2022) con TVP-VAR-SV. Se acercan mucho a los métodos previstos y a H3.
- **Propuesta:** leerlos primero y centrar el aporte en separar régimen de metas y dolarización a tipo de cambio constante. Por verificar si ya lo hacen.

### 10. Referencia de McCarthy

- **Qué se decide:** la tabla de metodología cita McCarthy (2000) y `referencias.bib` tiene la versión de 2007.
- **Propuesta:** citar la de 2007, publicada en revista, después de contrastarla con la fuente.

## Equipo

- Piero
- Compañera (completar nombre)
