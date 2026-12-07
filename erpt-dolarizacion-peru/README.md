# Traspaso cambiario (ERPT) en el Perú: metas de inflación y dolarización parcial

Proyecto académico que evalúa cómo las variaciones del tipo de cambio se transmiten a los precios en el Perú
bajo el régimen de metas explícitas de inflación del BCRP (desde 2002) y en un contexto de dolarización parcial.

## Pregunta de investigación

¿Cómo ha cambiado el traspaso del tipo de cambio a los precios (importados, al por mayor y al consumidor) en el Perú
desde la adopción de metas de inflación, y qué papel juega el grado de dolarización financiera en esa transmisión?

## Hipótesis

1. **H1.** El traspaso cambiario a la inflación al consumidor se redujo tras la adopción de metas de inflación (2002),
   por el anclaje de expectativas y la mayor credibilidad del BCRP.
2. **H2.** El traspaso es variable en el tiempo y mayor en periodos de alta dolarización financiera
   (canal de hojas de balance y precios fijados en dólares).
3. **H3.** El traspaso es asimétrico: depreciaciones grandes se transmiten más que apreciaciones o choques pequeños.

## Métodos previstos

- **TVP-VAR** (VAR con parámetros cambiantes en el tiempo y volatilidad estocástica) para estimar la evolución del ERPT.
- **Proyecciones locales** (Jordà, 2005), incluyendo interacciones con el ratio de dolarización y variables de estado.
- Datos mensuales del **BCRP** (series estadísticas, API BCRPData) e INEI.

## Estructura del repositorio

```
├── README.md            ← este archivo
├── CLAUDE.md / AGENTS.md← instrucciones para asistentes de IA
├── ia/                  ← memoria compartida del proyecto (contexto, tareas, glosario, bitácora, prompts)
├── literatura/          ← PDFs, fichas de papers, mapa de canales, referencias.bib
├── data/
│   ├── raw/             ← datos descargados sin modificar (BCRP, INEI)
│   ├── interim/         ← datos en limpieza
│   └── processed/       ← datos listos para estimar
├── notebooks/           ← exploración y estimaciones (numerados: 01_, 02_, ...)
├── src/erpt/            ← paquete Python: datos BCRP, modelos, gráficos
├── resultados/          ← figuras, tablas y modelos estimados
└── paper/               ← borrador del documento final
```

## Cómo usar

```bash
# 1. Clonar
git clone https://github.com/CCDE-DataLab/erpt-dolarizacion-peru.git
cd erpt-dolarizacion-peru

# 2. Crear entorno e instalar dependencias
python -m venv .venv
# Windows:  .venv\Scripts\activate      Linux/Mac:  source .venv/bin/activate
pip install -r requirements.txt

# 3. Descargar una serie del BCRP (ejemplo: tipo de cambio interbancario)
python -c "from src.erpt.datos import descargar_bcrp; print(descargar_bcrp('CODIGO_BCRP', '2003-1', '2024-12').tail())"
```

### Flujo de trabajo en equipo

1. Antes de trabajar: `git pull`, leer `ia/tareas.md` y la última entrada de `ia/bitacora/`.
2. Al terminar: escribir tu entrada en `ia/bitacora/AAAA-MM-DD_autor.md`, actualizar `ia/tareas.md`,
   luego `git add . && git commit -m "mensaje" && git push`.
3. Cada paper leído tiene su ficha en `literatura/resumenes/` (copiar `_plantilla.md`) y su entrada en `literatura/referencias.bib`.

## Autores

Piero y compañera, CCDE DataLab.
