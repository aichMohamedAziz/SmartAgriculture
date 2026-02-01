FROM python:3.11-slim

WORKDIR /app

# Installer les dépendances système
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copier les requirements et installer les dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code de l'application
COPY . .

# Exposer le port
EXPOSE 5000

# Variable d'environnement
ENV FLASK_APP=app/main.py
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

# Commande de démarrage
CMD ["python", "app/main.py"]
