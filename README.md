# ¿Cuál es el mejor modelo YOLO para medir tusas de maíz?

**Autor:** Jair Alejandro Mallma Morales · **Página web:** https://jair1977.github.io/yolo-tusas-maiz/

Comparación de 120 modelos YOLO (v8 y v11; tamaños n, s, m, l, x; 3 repeticiones; 20, 50, 100 y 150 épocas)
que miden el largo y el ancho de la tusa de maíz, contra las medidas con vernier de 30 tusas (T101–T130).

**Resultado:** el mejor modelo según el criterio usado (detectar las 30 tusas → mayor R² promedio → menor RMSE)
es `train_maiz_v8-s-1-_100`: 30/30 tusas, R² = 0,990 (largo) y 0,883 (ancho).

## Contenido del repositorio

| Archivo / carpeta | Qué es |
|---|---|
| `index.qmd` | Código fuente (Quarto + Python) con las 4 secciones del trabajo. |
| `estilos-v2.css` | Ajustes de diseño sobre el tema *cosmo*. |
| `index.html`, `index_files/` | Página web generada, publicada con GitHub Pages (gráficos interactivos con Plotly). |
| `datos/medidas_reales.csv` | Medidas reales con vernier (mm). |
| `datos/predicciones/*.xlsx` | 30 archivos, uno por foto, con las predicciones de los 120 modelos (cm). |
| `resultados/metricas_120_modelos.csv` | Tabla completa de métricas (se genera al renderizar). |
| `requirements.txt` | Librerías de Python necesarias. |

## Cómo reproducirlo

Requiere [Quarto](https://quarto.org) y Python. Todas las rutas son relativas a la carpeta del repositorio:

```bash
git clone https://github.com/Jair1977/yolo-tusas-maiz.git
cd yolo-tusas-maiz
pip install -r requirements.txt
quarto render index.qmd        # ejecuta el análisis y genera index.html
```

Probado con Quarto 1.8, Python 3.13, pandas 3.0, numpy 2.5, plotly 7.2 e itables 2.9.
