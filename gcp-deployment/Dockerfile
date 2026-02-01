FROM python:3.10-slim

WORKDIR /app

# Install dependencies
# We copy requirements from the subfolder.
# This assumes the build context is the repository root.
COPY gcp-deployment/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the model from the repository root
COPY butterfly-model.tflite .

# Copy the application code
COPY gcp-deployment/main.py .

# Expose the port (Cloud Run sets PORT env var)
ENV PORT=8080

# Start the application
CMD uvicorn main:app --host 0.0.0.0 --port ${PORT}
