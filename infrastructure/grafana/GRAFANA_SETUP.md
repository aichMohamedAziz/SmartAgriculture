# Configuration Grafana pour Smart Agriculture

## 🎯 Objectif

Configurer Grafana pour visualiser les données des capteurs agricoles en temps réel.

---

## 🔌 Connexion à MongoDB

### Méthode 1: Plugin MongoDB

1. **Installer le plugin MongoDB pour Grafana**

Se connecter au conteneur Grafana:
```bash
docker exec -it grafana bash
grafana-cli plugins install grafana-mongodb-datasource
exit
docker restart grafana
```

2. **Configurer la source de données**

- Aller sur http://localhost:3000
- Login: admin / admin123
- Configuration > Data Sources > Add data source
- Chercher "MongoDB"
- Configuration:
  - URL: `mongodb://admin:smartagri123@mongodb:27017/agriculture`
  - Database: `agriculture`
  - Tester la connexion

### Méthode 2: Via API Backend (Recommandé)

Utiliser l'API Flask comme source de données JSON.

1. **Configurer JSON API Data Source**

- Configuration > Data Sources > Add data source
- Chercher "JSON API"
- Configuration:
  - URL: `http://backend:5000/api`
  - Headers: Content-Type: application/json

---

## 📊 Dashboards à Créer

### Dashboard 1: Vue d'Ensemble

**Nom**: Smart Agriculture - Overview

**Panels**:

1. **Stat - Nombre Total de Capteurs**
   - Query: `GET /api/dashboard/overview`
   - Field: `data.total_sensors`

2. **Stat - Capteurs Actifs**
   - Query: `GET /api/dashboard/overview`
   - Field: `data.active_sensors`
   - Couleur: Vert si > 0

3. **Stat - Lectures Récentes (1h)**
   - Query: `GET /api/dashboard/overview`
   - Field: `data.recent_readings`

4. **Table - État des Capteurs**
   - Query: `GET /api/sensors`
   - Colonnes: sensor_id, location, last_reading, total_readings

---

### Dashboard 2: Monitoring Temps Réel

**Nom**: Smart Agriculture - Real-Time Monitoring

**Panels**:

1. **Time Series - Température**
   - Query: `GET /api/sensors/sensor_001/readings?limit=100`
   - Field: `readings.temperature.value`
   - Refresh: 10s

2. **Time Series - Humidité du Sol**
   - Query: `GET /api/sensors/sensor_001/readings?limit=100`
   - Field: `readings.soil_humidity.value`
   - Seuils:
     - Rouge: < 30
     - Orange: 30-50
     - Vert: 50-70
     - Bleu: > 70

3. **Gauge - pH du Sol**
   - Query: `GET /api/sensors/sensor_001/latest`
   - Field: `readings.soil_ph.value`
   - Min: 5.5, Max: 7.5, Optimal: 6.5

4. **Gauge - Luminosité**
   - Query: `GET /api/sensors/sensor_001/latest`
   - Field: `readings.luminosity.value`
   - Unit: lux

---

### Dashboard 3: Prédictions d'Irrigation

**Nom**: Smart Agriculture - Irrigation Predictions

**Panels**:

1. **Stat - Besoin d'Irrigation (%)**
   - Query: `POST /api/predictions/irrigation/sensor/sensor_001`
   - Field: `prediction.irrigation_need_percent`
   - Couleurs:
     - Vert: < 30
     - Orange: 30-60
     - Rouge: > 60

2. **Stat - Volume d'Eau Recommandé**
   - Query: `POST /api/predictions/irrigation/sensor/sensor_001`
   - Field: `prediction.water_volume_liters`
   - Unit: Litres

3. **Text Panel - Recommandation**
   - Query: `POST /api/predictions/irrigation/sensor/sensor_001`
   - Field: `prediction.action`

4. **Table - Facteurs d'Impact**
   - Query: `POST /api/predictions/irrigation/sensor/sensor_001`
   - Field: `prediction.factors`

---

### Dashboard 4: Alertes et Anomalies

**Nom**: Smart Agriculture - Alerts

**Panels**:

1. **Stat - Nombre d'Alertes Actives**
   - Query: `GET /api/dashboard/alerts`
   - Field: `count`
   - Couleur: Rouge si > 0

2. **Table - Alertes Détaillées**
   - Query: `GET /api/dashboard/alerts`
   - Colonnes: sensor_id, type, severity, message, timestamp
   - Filtres: Par type, par sévérité

3. **Bar Chart - Alertes par Capteur**
   - Grouper les alertes par sensor_id

4. **Pie Chart - Alertes par Type**
   - Grouper par type (temperature, humidity, ph)

---

## 🎨 Configuration des Panels

### Exemple: Time Series pour la Température

```json
{
  "type": "timeseries",
  "title": "Température des Capteurs",
  "datasource": "JSON API",
  "targets": [
    {
      "url": "/api/sensors/${sensor_id}/readings?limit=100",
      "method": "GET",
      "jsonPath": "$.data[*].readings.temperature.value"
    }
  ],
  "fieldConfig": {
    "defaults": {
      "unit": "celsius",
      "color": {
        "mode": "thresholds"
      },
      "thresholds": {
        "steps": [
          { "value": 0, "color": "blue" },
          { "value": 15, "color": "green" },
          { "value": 30, "color": "orange" },
          { "value": 35, "color": "red" }
        ]
      }
    }
  },
  "options": {
    "legend": {
      "displayMode": "list",
      "placement": "bottom"
    }
  }
}
```

---

## 🔔 Configuration des Alertes

### Alerte: Sol Trop Sec

```yaml
name: Sol Trop Sec
condition: |
  WHEN avg() OF query(A, 5m, now) IS BELOW 30
message: |
  ⚠️ ALERTE: Le capteur {{sensor_id}} détecte un sol trop sec ({{value}}%)
  Irrigation recommandée !
notifications:
  - email
  - slack
frequency: 15m
```

### Alerte: Température Élevée

```yaml
name: Température Élevée
condition: |
  WHEN avg() OF query(B, 5m, now) IS ABOVE 35
message: |
  🌡️ ALERTE: Température élevée détectée ({{value}}°C)
  Risque de stress thermique pour les cultures
notifications:
  - email
frequency: 30m
```

---

## 📋 Variables de Dashboard

Pour rendre les dashboards dynamiques:

### Variable: Sensor ID

```
Name: sensor_id
Type: Query
Query: /api/sensors
JSONPath: $.data[*].sensor_id
Multi-value: Yes
Include All: Yes
```

### Variable: Time Range

```
Name: timerange
Type: Custom
Options: 1h, 6h, 12h, 24h, 7d
Default: 24h
```

---

## 🎨 Thèmes et Personnalisation

### Couleurs Recommandées

- **Température**: Dégradé Bleu → Vert → Orange → Rouge
- **Humidité**: Dégradé Rouge → Orange → Vert → Bleu
- **pH**: Dégradé Rouge → Vert (optimal 6-7)
- **Luminosité**: Dégradé Gris → Jaune

### Layout Recommandé

```
┌─────────────────────────────────────────┐
│  STATS (Total, Actifs, Lectures)        │
├───────────┬───────────┬─────────────────┤
│ Temp      │ Humidity  │ pH & Luminosity │
│ (Graph)   │ (Graph)   │ (Gauges)        │
├───────────┴───────────┴─────────────────┤
│  Tableau des Capteurs                   │
└─────────────────────────────────────────┘
```

---

## 🔄 Auto-Refresh

Configurer l'auto-refresh pour les dashboards temps réel:

- Dashboard Settings > Time options
- Auto-refresh: 10s, 30s, 1m (selon les besoins)

---

## 📤 Export des Dashboards

Les dashboards peuvent être exportés en JSON pour partage:

1. Dashboard Settings > JSON Model
2. Copier le JSON
3. Sauvegarder dans `infrastructure/grafana/dashboards/`

---

## 🚀 Quick Start

### 1. Accéder à Grafana

```bash
# Ouvrir dans le navigateur
http://localhost:3000

# Login
User: admin
Pass: admin123
```

### 2. Ajouter la Source de Données

- Configuration → Data Sources
- Add data source → JSON API
- URL: http://backend:5000/api
- Save & Test

### 3. Importer un Dashboard

- Create → Import
- Upload JSON file ou copier/coller le JSON
- Select data source
- Import

### 4. Créer des Alertes

- Edit Panel → Alert tab
- Create Alert
- Configurer conditions et notifications

---

## 📊 Dashboards Avancés

### Avec Transformation de Données

Grafana permet de transformer les données:

- **Merge**: Combiner plusieurs queries
- **Filter**: Filtrer les valeurs
- **Calculate**: Calculer moyennes, sommes, etc.
- **Rename**: Renommer les champs

### Avec Annotations

Ajouter des annotations pour marquer des événements:

- Irrigation effectuée
- Maintenance des capteurs
- Changements de configuration

---

## 📝 Notes

- Les dashboards nécessitent que l'API soit en cours d'exécution
- Vérifier que les données sont présentes dans MongoDB
- Tester chaque panel individuellement avant de créer le dashboard complet
- Utiliser des variables pour rendre les dashboards réutilisables

---

**Pour plus d'informations**: [Documentation Grafana](https://grafana.com/docs/)
