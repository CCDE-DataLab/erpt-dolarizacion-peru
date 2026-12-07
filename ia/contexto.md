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

## Datos (BCRP / INEI) — códigos por verificar en BCRPData

| Variable | Fuente | Código BCRP | Estado |
|---|---|---|---|
| Tipo de cambio interbancario (S/ por US$), mensual | BCRP | por verificar | pendiente |
| IPC Lima Metropolitana (índice) | BCRP/INEI | por verificar | pendiente |
| IPC subyacente | BCRP | por verificar | pendiente |
| Índice de precios al por mayor | BCRP/INEI | por verificar | pendiente |
| Índice de precios de importaciones | BCRP | por verificar | pendiente |
| Coeficiente de dolarización del crédito / liquidez | BCRP | por verificar | pendiente |
| Tasa de referencia / tasa interbancaria | BCRP | por verificar | pendiente |
| Brecha del producto o PBI mensual | BCRP/INEI | por verificar | pendiente |

Buscar los códigos en https://estadisticas.bcrp.gob.pe/estadisticas/series/ y anotarlos aquí.

## Decisiones tomadas

- 2026-12-07: Se crea la estructura del repositorio. Idioma del proyecto: español.

## Equipo

- Piero
- Compañera (completar nombre)
