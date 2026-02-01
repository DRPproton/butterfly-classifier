# Deployment to Google Cloud Run

This folder contains the configuration to deploy the Butterfly Classifier to Google Cloud Run using FastAPI.

## Prerequisites
- Google Cloud SDK (`gcloud`) installed and authenticated.
- Docker installed.

## 1. Build the Docker Image
Run this command from the **root** of the repository (the parent directory of this folder). This is necessary so that the Docker build context includes the `butterfly-model.tflite` file located in the root.

```bash
docker build -f gcp-deployment/Dockerfile -t butterfly-classifier-gcp .
```

## 2. Test Locally
You can run the container locally to ensure everything is working before deploying.

```bash
docker run -it --rm -p 8080:8080 -e PORT=8080 butterfly-classifier-gcp
```

In another terminal, you can run the provided test script:

```bash
python gcp-deployment/test_gcp_local.py
```

Or use `curl`:

```bash
curl -X POST "http://localhost:8080/predict" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://i2.wp.com/www.dorsetbutterflies.com/wordpress/wp-content/uploads/2018/08/Adonis-Blue-James-Gould-2017-crop.jpg?fit=2103%2C1402&ssl=1"}'
```

## 3. Deploy to Cloud Run

### Option A: Deploy from source (simplest if you have the source code)
You can let Cloud Build build the container for you. From the repository root:

```bash
gcloud run deploy butterfly-classifier \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```
*Note: This might require a slightly different configuration `gcloud run deploy --source` usually looks for a Dockerfile in the current directory. Since our Dockerfile is in `gcp-deployment/Dockerfile`, it's better to use the image-based deployment (Option B).*

### Option B: Build and Push Image (Recommended)

1.  **Set your Project ID:**
    ```bash
    export PROJECT_ID=$(gcloud config get-value project)
    ```

2.  **Tag the image:**
    We will use Google Container Registry (GCR) or Artifact Registry. Here we use GCR for simplicity.
    ```bash
    docker tag butterfly-classifier-gcp gcr.io/$PROJECT_ID/butterfly-classifier
    ```

3.  **Push the image:**
    ```bash
    docker push gcr.io/$PROJECT_ID/butterfly-classifier
    ```

4.  **Deploy:**
    ```bash
    gcloud run deploy butterfly-classifier \
      --image gcr.io/$PROJECT_ID/butterfly-classifier \
      --platform managed \
      --region us-central1 \
      --allow-unauthenticated \
      --memory 512Mi
    ```

## API Usage
Once deployed, you will get a Service URL (e.g., `https://butterfly-classifier-xyz-uc.a.run.app`).

Send a POST request to `/predict`:

```json
{
  "url": "https://i2.wp.com/www.dorsetbutterflies.com/wordpress/wp-content/uploads/2018/08/Adonis-Blue-James-Gould-2017-crop.jpg?fit=2103%2C1402&ssl=1"
}
```

Response:
```json
{
  "prediction": "ADONIS"
}
```
