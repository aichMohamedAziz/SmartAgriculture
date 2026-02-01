# Guide d'Intégration BigQuery

## 🎯 Objectif

Intégrer Google BigQuery pour le stockage et l'analyse de données à grande échelle.

---

## 📋 Prérequis

1. Compte Google Cloud Platform (Free Tier disponible)
2. Python 3.9+
3. Bibliothèques Google Cloud installées

```bash
pip install google-cloud-bigquery google-cloud-storage
```

---

## 🔧 Configuration Initiale

### Étape 1: Créer un Projet GCP

1. Aller sur [Google Cloud Console](https://console.cloud.google.com/)
2. Créer un nouveau projet: "smart-agriculture"
3. Noter le Project ID

### Étape 2: Activer l'API BigQuery

1. Dans le menu, aller à "APIs & Services"
2. Cliquer sur "Enable APIs and Services"
3. Chercher "BigQuery API"
4. Cliquer sur "Enable"

### Étape 3: Créer un Compte de Service

1. IAM & Admin > Service Accounts
2. Créer un compte de service:
   - Nom: "smart-agri-bigquery"
   - Rôles:
     - BigQuery Admin
     - Storage Admin
3. Créer une clé JSON
4. Télécharger le fichier `credentials.json`
5. Placer dans `backend/credentials/bigquery-credentials.json`

### Étape 4: Configurer les Variables d'Environnement

Ajouter dans `backend/.env`:

```env
# Google Cloud Configuration
GCP_PROJECT_ID=smart-agriculture-xxxxx
GCP_DATASET_ID=agriculture_data
GOOGLE_APPLICATION_CREDENTIALS=credentials/bigquery-credentials.json
BIGQUERY_ENABLED=true
```

---

## 🗄️ Création du Dataset et des Tables

### Script de Création

Créer `backend/scripts/setup_bigquery.py`:

```python
from google.cloud import bigquery
import os

# Configuration
project_id = os.getenv('GCP_PROJECT_ID')
dataset_id = os.getenv('GCP_DATASET_ID')
credentials_path = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')

# Initialiser le client
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = credentials_path
client = bigquery.Client(project=project_id)

# Créer le dataset
dataset_ref = f"{project_id}.{dataset_id}"
dataset = bigquery.Dataset(dataset_ref)
dataset.location = "US"
dataset.description = "Agriculture sensor data and analytics"

try:
    dataset = client.create_dataset(dataset, exists_ok=True)
    print(f"✓ Dataset {dataset_id} créé")
except Exception as e:
    print(f"✗ Erreur: {e}")

# Schéma de la table sensor_readings
schema_readings = [
    bigquery.SchemaField("sensor_id", "STRING", mode="REQUIRED"),
    bigquery.SchemaField("location", "STRING", mode="REQUIRED"),
    bigquery.SchemaField("timestamp", "TIMESTAMP", mode="REQUIRED"),
    bigquery.SchemaField("temperature", "FLOAT64", mode="NULLABLE"),
    bigquery.SchemaField("soil_humidity", "FLOAT64", mode="NULLABLE"),
    bigquery.SchemaField("soil_ph", "FLOAT64", mode="NULLABLE"),
    bigquery.SchemaField("luminosity", "INTEGER", mode="NULLABLE"),
    bigquery.SchemaField("battery_level", "INTEGER", mode="NULLABLE"),
    bigquery.SchemaField("signal_strength", "INTEGER", mode="NULLABLE"),
]

# Créer la table sensor_readings
table_ref = f"{dataset_ref}.sensor_readings"
table = bigquery.Table(table_ref, schema=schema_readings)
table.time_partitioning = bigquery.TimePartitioning(
    type_=bigquery.TimePartitioningType.DAY,
    field="timestamp",
)

try:
    table = client.create_table(table, exists_ok=True)
    print(f"✓ Table sensor_readings créée")
except Exception as e:
    print(f"✗ Erreur: {e}")

# Schéma de la table irrigation_predictions
schema_predictions = [
    bigquery.SchemaField("prediction_id", "STRING", mode="REQUIRED"),
    bigquery.SchemaField("sensor_id", "STRING", mode="REQUIRED"),
    bigquery.SchemaField("timestamp", "TIMESTAMP", mode="REQUIRED"),
    bigquery.SchemaField("irrigation_need_percent", "FLOAT64", mode="NULLABLE"),
    bigquery.SchemaField("water_volume_liters", "FLOAT64", mode="NULLABLE"),
    bigquery.SchemaField("action", "STRING", mode="NULLABLE"),
    bigquery.SchemaField("confidence", "FLOAT64", mode="NULLABLE"),
    bigquery.SchemaField("model_version", "STRING", mode="NULLABLE"),
]

# Créer la table irrigation_predictions
table_ref = f"{dataset_ref}.irrigation_predictions"
table = bigquery.Table(table_ref, schema=schema_predictions)
table.time_partitioning = bigquery.TimePartitioning(
    type_=bigquery.TimePartitioningType.DAY,
    field="timestamp",
)

try:
    table = client.create_table(table, exists_ok=True)
    print(f"✓ Table irrigation_predictions créée")
except Exception as e:
    print(f"✗ Erreur: {e}")

print("\n✅ Configuration BigQuery terminée")
```

Exécuter:
```bash
cd backend
python scripts/setup_bigquery.py
```

---

## 📤 Service de Synchronisation

Créer `backend/app/services/bigquery_service.py`:

```python
"""
Service BigQuery
Synchronise les données MongoDB vers BigQuery
"""

from google.cloud import bigquery
from datetime import datetime
import os
import uuid

class BigQueryService:
    """Service pour interagir avec BigQuery"""
    
    def __init__(self):
        self.project_id = os.getenv('GCP_PROJECT_ID')
        self.dataset_id = os.getenv('GCP_DATASET_ID')
        credentials_path = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')
        
        os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = credentials_path
        self.client = bigquery.Client(project=self.project_id)
        
        self.enabled = os.getenv('BIGQUERY_ENABLED', 'false').lower() == 'true'
        
        if self.enabled:
            print("✓ BigQuery Service initialisé")
    
    def insert_sensor_reading(self, sensor_data):
        """Insérer une lecture de capteur dans BigQuery"""
        if not self.enabled:
            return None
        
        try:
            table_ref = f"{self.project_id}.{self.dataset_id}.sensor_readings"
            
            # Transformer les données
            row = {
                "sensor_id": sensor_data['sensor_id'],
                "location": sensor_data['location'],
                "timestamp": sensor_data['timestamp'],
                "temperature": sensor_data['readings']['temperature']['value'],
                "soil_humidity": sensor_data['readings']['soil_humidity']['value'],
                "soil_ph": sensor_data['readings']['soil_ph']['value'],
                "luminosity": sensor_data['readings']['luminosity']['value'],
                "battery_level": sensor_data['metadata']['battery_level'],
                "signal_strength": sensor_data['metadata']['signal_strength'],
            }
            
            # Insérer
            errors = self.client.insert_rows_json(table_ref, [row])
            
            if errors:
                print(f"✗ Erreur BigQuery: {errors}")
                return None
            
            return True
            
        except Exception as e:
            print(f"✗ Erreur lors de l'insertion BigQuery: {e}")
            return None
    
    def insert_irrigation_prediction(self, sensor_id, prediction):
        """Insérer une prédiction d'irrigation dans BigQuery"""
        if not self.enabled:
            return None
        
        try:
            table_ref = f"{self.project_id}.{self.dataset_id}.irrigation_predictions"
            
            # Transformer les données
            row = {
                "prediction_id": str(uuid.uuid4()),
                "sensor_id": sensor_id,
                "timestamp": datetime.now().isoformat(),
                "irrigation_need_percent": prediction['irrigation_need_percent'],
                "water_volume_liters": prediction['water_volume_liters'],
                "action": prediction['action'],
                "confidence": prediction['confidence'],
                "model_version": prediction['model_version'],
            }
            
            # Insérer
            errors = self.client.insert_rows_json(table_ref, [row])
            
            if errors:
                print(f"✗ Erreur BigQuery: {errors}")
                return None
            
            return True
            
        except Exception as e:
            print(f"✗ Erreur lors de l'insertion BigQuery: {e}")
            return None
    
    def query_sensor_statistics(self, sensor_id=None, days=7):
        """Requête pour obtenir des statistiques"""
        if not self.enabled:
            return None
        
        try:
            query = f"""
            SELECT
                sensor_id,
                DATE(timestamp) as date,
                AVG(temperature) as avg_temperature,
                AVG(soil_humidity) as avg_humidity,
                AVG(soil_ph) as avg_ph,
                AVG(luminosity) as avg_luminosity,
                COUNT(*) as reading_count
            FROM `{self.project_id}.{self.dataset_id}.sensor_readings`
            WHERE timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL {days} DAY)
            """
            
            if sensor_id:
                query += f" AND sensor_id = '{sensor_id}'"
            
            query += " GROUP BY sensor_id, date ORDER BY date DESC"
            
            query_job = self.client.query(query)
            results = query_job.result()
            
            return [dict(row) for row in results]
            
        except Exception as e:
            print(f"✗ Erreur lors de la requête BigQuery: {e}")
            return None


# Instance singleton
bigquery_service = BigQueryService()


def get_bigquery_service():
    """Helper pour obtenir le service BigQuery"""
    return bigquery_service
```

---

## 🔄 Intégration dans le MQTT Subscriber

Modifier `backend/app/services/mqtt_subscriber.py`:

```python
def store_sensor_data(self, data):
    """Stocker les données du capteur dans MongoDB et BigQuery"""
    try:
        # MongoDB
        collection = get_collection('sensor_readings')
        result = collection.insert_one(data)
        
        # BigQuery (si activé)
        from app.services.bigquery_service import get_bigquery_service
        bq_service = get_bigquery_service()
        bq_service.insert_sensor_reading(data)
        
        # Mettre à jour les statistiques
        self.update_sensor_stats(data)
        
        return str(result.inserted_id)
    except Exception as e:
        print(f"✗ Erreur lors du stockage: {e}")
        return None
```

---

## 📊 Requêtes BigQuery Utiles

### 1. Statistiques Quotidiennes

```sql
SELECT
    sensor_id,
    DATE(timestamp) as date,
    AVG(temperature) as avg_temp,
    AVG(soil_humidity) as avg_humidity,
    MIN(soil_humidity) as min_humidity,
    MAX(temperature) as max_temp,
    COUNT(*) as readings
FROM `smart-agriculture.agriculture_data.sensor_readings`
WHERE timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)
GROUP BY sensor_id, date
ORDER BY date DESC, sensor_id;
```

### 2. Prédictions d'Irrigation par Jour

```sql
SELECT
    sensor_id,
    DATE(timestamp) as date,
    AVG(irrigation_need_percent) as avg_need,
    SUM(water_volume_liters) as total_water,
    COUNT(*) as prediction_count
FROM `smart-agriculture.agriculture_data.irrigation_predictions`
WHERE timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 30 DAY)
GROUP BY sensor_id, date
ORDER BY date DESC;
```

### 3. Capteurs Nécessitant une Irrigation

```sql
SELECT
    sr.sensor_id,
    sr.location,
    sr.soil_humidity,
    sr.temperature,
    ip.irrigation_need_percent,
    ip.water_volume_liters,
    ip.action
FROM `smart-agriculture.agriculture_data.sensor_readings` sr
JOIN `smart-agriculture.agriculture_data.irrigation_predictions` ip
  ON sr.sensor_id = ip.sensor_id
  AND TIMESTAMP_DIFF(sr.timestamp, ip.timestamp, SECOND) < 60
WHERE ip.irrigation_need_percent > 60
  AND sr.timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 1 HOUR)
ORDER BY ip.irrigation_need_percent DESC;
```

### 4. Tendances Hebdomadaires

```sql
SELECT
    sensor_id,
    EXTRACT(WEEK FROM timestamp) as week,
    AVG(temperature) as avg_temp,
    AVG(soil_humidity) as avg_humidity,
    STDDEV(temperature) as temp_variance
FROM `smart-agriculture.agriculture_data.sensor_readings`
WHERE timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 12 WEEK)
GROUP BY sensor_id, week
ORDER BY week DESC, sensor_id;
```

---

## 📈 Création de Vues BigQuery

### Vue: Latest Sensor Status

```sql
CREATE OR REPLACE VIEW `smart-agriculture.agriculture_data.latest_sensor_status` AS
WITH ranked_readings AS (
  SELECT
    *,
    ROW_NUMBER() OVER (
      PARTITION BY sensor_id 
      ORDER BY timestamp DESC
    ) as rn
  FROM `smart-agriculture.agriculture_data.sensor_readings`
)
SELECT
  sensor_id,
  location,
  timestamp as last_reading,
  temperature,
  soil_humidity,
  soil_ph,
  luminosity,
  battery_level,
  signal_strength
FROM ranked_readings
WHERE rn = 1;
```

### Vue: Daily Irrigation Summary

```sql
CREATE OR REPLACE VIEW `smart-agriculture.agriculture_data.daily_irrigation_summary` AS
SELECT
  DATE(timestamp) as date,
  COUNT(DISTINCT sensor_id) as sensors_checked,
  AVG(irrigation_need_percent) as avg_need_percent,
  SUM(water_volume_liters) as total_water_liters,
  SUM(CASE WHEN irrigation_need_percent > 60 THEN 1 ELSE 0 END) as critical_count
FROM `smart-agriculture.agriculture_data.irrigation_predictions`
GROUP BY date
ORDER BY date DESC;
```

---

## 🔗 API Endpoint pour BigQuery

Créer `backend/app/api/analytics.py`:

```python
"""
API Routes pour les analytics BigQuery
"""

from flask import Blueprint, jsonify, request
from app.services.bigquery_service import get_bigquery_service

bp = Blueprint('analytics', __name__)


@bp.route('/sensor-statistics', methods=['GET'])
def get_sensor_statistics():
    """Obtenir les statistiques d'un capteur depuis BigQuery"""
    try:
        sensor_id = request.args.get('sensor_id')
        days = int(request.args.get('days', 7))
        
        bq_service = get_bigquery_service()
        
        if not bq_service.enabled:
            return jsonify({
                'success': False,
                'error': 'BigQuery non activé'
            }), 503
        
        stats = bq_service.query_sensor_statistics(sensor_id, days)
        
        return jsonify({
            'success': True,
            'data': stats
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
```

Enregistrer dans `backend/app/main.py`:

```python
from app.api import sensors, predictions, dashboard, analytics
app.register_blueprint(analytics.bp, url_prefix='/api/analytics')
```

---

## 💰 Coûts et Optimisation

### Free Tier de BigQuery

- **Stockage**: 10 GB gratuits
- **Requêtes**: 1 TB de données traitées par mois
- **Streaming**: 2 GB d'inserts par mois

### Optimisation des Coûts

1. **Partitionnement par Date**
   - Déjà configuré sur la colonne `timestamp`
   - Réduit la quantité de données scannées

2. **Clustering**
```python
table.clustering_fields = ["sensor_id"]
```

3. **Limiter les Requêtes**
   - Utiliser WHERE avec des dates
   - Limiter les SELECT *

4. **Batch Inserts**
   - Insérer par lots plutôt qu'une par une
   - Réduire les coûts de streaming

---

## 📝 Checklist d'Intégration

- [ ] Compte GCP créé
- [ ] Projet GCP configuré
- [ ] API BigQuery activée
- [ ] Compte de service créé
- [ ] Credentials JSON téléchargés
- [ ] Variables d'environnement configurées
- [ ] Dataset créé
- [ ] Tables créées
- [ ] Service BigQuery implémenté
- [ ] Tests de connexion réussis
- [ ] Synchronisation MongoDB → BigQuery active
- [ ] Vues BigQuery créées
- [ ] API analytics créée

---

## 🔍 Debugging

### Vérifier la Connexion

```python
from google.cloud import bigquery
import os

os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'path/to/credentials.json'
client = bigquery.Client(project='your-project-id')

# Lister les datasets
datasets = list(client.list_datasets())
print(f"Datasets: {[d.dataset_id for d in datasets]}")

# Lister les tables
tables = list(client.list_tables('agriculture_data'))
print(f"Tables: {[t.table_id for t in tables]}")
```

### Logs

Activer les logs détaillés:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

## 📚 Ressources

- [BigQuery Documentation](https://cloud.google.com/bigquery/docs)
- [Python Client Library](https://cloud.google.com/python/docs/reference/bigquery/latest)
- [Free Tier Details](https://cloud.google.com/bigquery/pricing#free-tier)
- [Best Practices](https://cloud.google.com/bigquery/docs/best-practices)

---

**Configuration terminée ! 🎉**
