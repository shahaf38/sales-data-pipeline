FROM python:3.11-slim
WORKDIR /app

RUN pip install --no-cache-dir pandas requests

COPY scripts/ /app/scripts/
CMD ["python", "/app/scripts/pipeline.py"]
