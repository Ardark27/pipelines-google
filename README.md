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

## Despliegue en Cloud Run con Cloud Build

El pipeline está en `cloudbuild.yaml`: construye la imagen, la sube a **Artifact Registry** y la despliega en Cloud Run.

### Preparación (una sola vez)

```bash
PROJECT_ID=$(gcloud config get-value project)
PROJECT_NUMBER=$(gcloud projects describe $PROJECT_ID --format='value(projectNumber)')
SA=${PROJECT_NUMBER}-compute@developer.gserviceaccount.com   # o la SA que use tu trigger

gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com

# Repositorio de Artifact Registry (si no existe ya)
gcloud artifacts repositories create cloud-run-source-deploy   --repository-format=docker --location=europe-west1

# Permisos para la cuenta de servicio del trigger
for ROLE in roles/run.admin roles/iam.serviceAccountUser roles/artifactregistry.writer roles/logging.logWriter; do
  gcloud projects add-iam-policy-binding $PROJECT_ID --member=serviceAccount:$SA --role=$ROLE
done
```

### Trigger

En Cloud Build → Triggers, edita el trigger del repo `Ardark27/pipelines-google`:
- **Configuración**: *Archivo de configuración de Cloud Build (yaml o json)*
- **Ubicación**: `/cloudbuild.yaml`

Las variables `_REGION`, `_AR_REPO` y `_SERVICE` pueden sobrescribirse en el trigger.
Cada push a `main` construirá y desplegará una nueva revisión.
