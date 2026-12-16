# ¿Cuál es el mejor modelo YOLO para medir tusas de maíz?

**Autor:** Jair Mallma Morales · **Página web:** https://jair1977.github.io/yolo-tusas-maiz/

Comparación de 120 modelos YOLO (v8 y v11; tamaños n, s, m, l, x; 3 repeticiones; 20, 50, 100 y 150 épocas)
que miden el largo y el ancho de la tusa de maíz, contra las medidas con vernier de 30 tusas (T101–T130).

**Resultado:** el mejor modelo según el criterio usado (detectar las 30 tusas → mayor R² promedio → menor RMSE)
es `train_maiz_v8-s-1-_100`: 30/30 tusas, R² = 0,990 (largo) y 0,883 (ancho).

## Contenido del repositorio

| Archivo / carpeta | Qué es |
|---|---|
| `analisis.ipynb` | Código fuente del análisis (Python), con las 4 secciones del trabajo. |
| `build_site.py` | Convierte el notebook ejecutado en la página `index.html` con diseño propio. |
| `index.html` | Página web publicada con GitHub Pages. |
| `datos/medidas_reales.csv` | Medidas reales con vernier (mm). |
| `datos/predicciones/*.xlsx` | 30 archivos, uno por foto, con las predicciones de los 120 modelos (cm). |
| `resultados/metricas_120_modelos.csv` | Tabla completa de métricas (se genera al ejecutar el notebook). |
| `requirements.txt` | Librerías necesarias. |

## Cómo reproducirlo

Todas las rutas son relativas, así que basta con trabajar desde la carpeta del repositorio:

```bash
git clone https://github.com/Jair1977/yolo-tusas-maiz.git
cd yolo-tusas-maiz
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace analisis.ipynb   # ejecuta el análisis
python build_site.py                                                  # genera index.html
```

Probado con Python 3.13, pandas 3.0, numpy 2.5 y matplotlib 3.11.
