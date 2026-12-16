# Pasos para publicar (antes de las 12:30)

1. Entra a https://github.com/new
   - Repository name: `yolo-tusas-maiz` (o el que quieras)
   - Marca **Public** y pulsa **Create repository**.
2. En el repositorio nuevo, pulsa **uploading an existing file**.
   Abre la carpeta `yolo-tusas-maiz` y arrastra TODO su contenido (index.html, analisis.ipynb, README.md, .nojekyll,
   y las carpetas `datos` y `resultados`). Pulsa **Commit changes**.
   (Si .nojekyll no se ve en Windows, no pasa nada: no es obligatorio.)
3. Ve a **Settings → Pages**. En "Build and deployment":
   Source = **Deploy from a branch**, Branch = **main**, carpeta **/(root)** → **Save**.
4. Espera 1–2 minutos y abre: `https://<tu-usuario>.github.io/yolo-tusas-maiz/`
5. En Moodle pega:
   - Página: `https://<tu-usuario>.github.io/yolo-tusas-maiz/`
   - Repositorio: `https://github.com/<tu-usuario>/yolo-tusas-maiz`
