# Merqedes Dealer - Production Dockerfile
# Python 3.12, Django 5, Gunicorn
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# System deps for PostgreSQL client and WeasyPrint/ReportLab if needed
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq5 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

COPY . .
RUN mkdir -p staticfiles media logs

# Collect static (run at build or at startup)
# RUN python manage.py collectstatic --noinput  # optional: do at build

EXPOSE 8000

# Use env for DB; run migrations and gunicorn at start
CMD ["sh", "-c", "python manage.py migrate --noinput && gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 3 --threads 2"]
