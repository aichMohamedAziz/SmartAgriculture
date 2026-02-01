"""
Guide d'utilisation du Backend API
"""

# 🚀 Démarrage Rapide

## Installation

1. Créer un environnement virtuel:
```bash
cd backend
python -m venv venv
```

2. Activer l'environnement:
- Windows: `venv\Scripts\activate`
- Linux/Mac: `source venv/bin/activate`

3. Installer les dépendances:
```bash
pip install -r requirements.txt
```

4. Configurer les variables d'environnement:
```bash
cp .env.example .env
# Éditer .env avec vos configurations
```

## Lancement

```bash
python app/main.py
```

L'API sera disponible sur: http://localhost:5000

---

# 📚 Documentation API

## Endpoints Disponibles

### 🏠 Base

#### GET /
Informations sur l'API
```bash
curl http://localhost:5000/
```

#### GET /health
Vérification de santé
```bash
curl http://localhost:5000/health
```

---

### 📡 Capteurs (/api/sensors)

#### GET /api/sensors
Liste tous les capteurs
```bash
curl http://localhost:5000/api/sensors
```

#### GET /api/sensors/<sensor_id>
Informations d'un capteur spécifique
```bash
curl http://localhost:5000/api/sensors/sensor_001
```

#### GET /api/sensors/<sensor_id>/readings?limit=100&hours=24
Lectures d'un capteur
```bash
curl "http://localhost:5000/api/sensors/sensor_001/readings?limit=50&hours=12"
```

#### GET /api/sensors/<sensor_id>/latest
Dernière lecture d'un capteur
```bash
curl http://localhost:5000/api/sensors/sensor_001/latest
```

#### GET /api/sensors/<sensor_id>/stats?hours=24
Statistiques d'un capteur
```bash
curl "http://localhost:5000/api/sensors/sensor_001/stats?hours=24"
```

---

### 🤖 Prédictions (/api/predictions)

#### POST /api/predictions/irrigation
Prédire les besoins en irrigation
```bash
curl -X POST http://localhost:5000/api/predictions/irrigation \
  -H "Content-Type: application/json" \
  -d '{
    "temperature": 28.5,
    "humidity": 35.0,
    "ph": 6.5,
    "luminosity": 55000
  }'
```

#### POST /api/predictions/irrigation/sensor/<sensor_id>
Prédiction basée sur les données d'un capteur
```bash
curl -X POST http://localhost:5000/api/predictions/irrigation/sensor/sensor_001
```

---

### 📊 Dashboard (/api/dashboard)

#### GET /api/dashboard/overview
Vue d'ensemble du système
```bash
curl http://localhost:5000/api/dashboard/overview
```

#### GET /api/dashboard/realtime
Données en temps réel de tous les capteurs
```bash
curl http://localhost:5000/api/dashboard/realtime
```

#### GET /api/dashboard/alerts
Alertes actives du système
```bash
curl http://localhost:5000/api/dashboard/alerts
```

---

# 🧪 Tests avec Python

```python
import requests

# Base URL
BASE_URL = "http://localhost:5000"

# Test 1: Obtenir tous les capteurs
response = requests.get(f"{BASE_URL}/api/sensors")
print(response.json())

# Test 2: Prédiction d'irrigation
data = {
    "temperature": 30.0,
    "humidity": 25.0,
    "ph": 6.8,
    "luminosity": 60000
}
response = requests.post(
    f"{BASE_URL}/api/predictions/irrigation",
    json=data
)
print(response.json())

# Test 3: Dashboard overview
response = requests.get(f"{BASE_URL}/api/dashboard/overview")
print(response.json())
```

---

# 🔄 Workflow Complet

1. **Démarrer l'infrastructure**:
   ```bash
   cd infrastructure
   docker-compose up -d
   ```

2. **Démarrer le backend**:
   ```bash
   cd backend
   python app/main.py
   ```

3. **Démarrer les capteurs IoT**:
   ```bash
   cd iot
   pip install -r requirements.txt
   python mqtt_publisher.py
   ```

4. **Tester l'API**:
   Les données des capteurs sont automatiquement collectées via MQTT
   et stockées dans MongoDB. Utilisez les endpoints API pour les consulter.

---

# 🐛 Dépannage

## Erreur de connexion MongoDB
- Vérifier que MongoDB est démarré: `docker ps`
- Vérifier l'URI dans `.env`

## Erreur de connexion MQTT
- Vérifier que Mosquitto est démarré
- Vérifier le broker et le port dans `.env`

## Erreur d'importation
- Réinstaller les dépendances: `pip install -r requirements.txt`

---

# 📝 Structure des Données

## Lecture de capteur (sensor_readings)
```json
{
  "sensor_id": "sensor_001",
  "location": "Parcelle A - Tomates",
  "timestamp": "2026-01-20T10:30:00",
  "readings": {
    "temperature": {
      "value": 25.5,
      "unit": "°C"
    },
    "soil_humidity": {
      "value": 45.0,
      "unit": "%",
      "level": "Optimal"
    },
    "soil_ph": {
      "value": 6.5,
      "unit": "pH"
    },
    "luminosity": {
      "value": 50000,
      "unit": "lux"
    }
  },
  "metadata": {
    "battery_level": 85,
    "signal_strength": 92
  }
}
```

## Prédiction d'irrigation
```json
{
  "irrigation_need_percent": 65.5,
  "water_volume_liters": 6.5,
  "action": "Irrigation immédiate requise",
  "confidence": 85.0,
  "factors": {
    "temperature_impact": "Haute",
    "humidity_impact": "Critique",
    "ph_impact": "Optimal",
    "luminosity_impact": "Haute"
  },
  "model_version": "v1.0.0"
}
```
