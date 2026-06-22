FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app/backend

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir gunicorn

COPY backend/ /app/backend/
COPY data/ /app/data/
COPY deployment/gcp/ /app/deployment/gcp/

RUN chmod +x /app/deployment/gcp/seed_demo.sh
RUN python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["gunicorn", "nvoms.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2", "--timeout", "120"]
