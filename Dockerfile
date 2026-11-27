
# Image Python officielle légère
FROM python:3.11-slim

# Répertoire de travail dans le conteneur
WORKDIR /app

# Variables Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Installer les dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copier le projet
COPY . .

# Port Flask
EXPOSE 5000

# Démarrer Flask avec Gunicorn en production
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "run:app"]
