# pipelines-google



App sencilla en **Streamlit** preparada para desplegarse en **Google Cloud Run** conectando este repositorio (despliegue continuo con Cloud Build).

## Ejecutar en local

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Con Docker

```bash
docker build -t streamlit-app .
docker run -p 8080:8080 streamlit-app
```

Abrir http://localhost:8080

## Despliegue en Cloud Run (desde el repo)

1. Cloud Run → **Crear servicio** → *Implementar continuamente desde un repositorio*.
2. Conectar GitHub y elegir `Ardark27/pipelines-google`, rama `main`.
3. Tipo de compilación: **Dockerfile** (ruta `/Dockerfile`).
4. Permitir invocaciones no autenticadas si quieres que sea pública.
5. Puerto del contenedor: `8080` (Cloud Run lo inyecta como `PORT`).

Cada push a `main` lanzará una nueva compilación y despliegue.
