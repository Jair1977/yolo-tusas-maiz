# Comparación de 120 modelos YOLO para medir tusas de maíz

Autor: **Jair Mallma Morales**

- `analisis.ipynb`: código fuente (Python). Lee los datos con rutas relativas desde `datos/`.
- `index.html`: página web generada a partir del notebook (la que publica GitHub Pages).
- `datos/`: `medidas_reales.csv` y la carpeta `predicciones/` con los 30 Excel.
- `resultados/metricas_120_modelos.csv`: tabla completa de métricas.

Para reproducir: `pip install pandas numpy matplotlib openpyxl jupyter` y luego
`jupyter nbconvert --to notebook --execute --inplace analisis.ipynb` y
`jupyter nbconvert --to html analisis.ipynb --output index`.
