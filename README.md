# Smart Agriculture 4.0

## 📋 Description du Projet
Application web de suivi et d'optimisation des cultures agricoles utilisant IoT, Big Data et Intelligence Artificielle.

## 🎯 Objectifs
- Collecter des données agricoles via capteurs IoT
- Transmettre les données vers le Cloud via MQTT
- Stocker et visualiser les données (NoSQL, Grafana, BigQuery)
- Prédire les besoins en irrigation avec un modèle IA
- Déployer le modèle sur le Cloud avec retour vers IoT gateway

## 🏗️ Architecture du Projet

```
┌─────────────┐      MQTT       ┌──────────────┐
│  Capteurs   │ ──────────────> │ MQTT Broker  │
│    IoT      │                 │  (Mosquitto) │
└─────────────┘                 └──────────────┘
                                       │
                                       ▼
                                ┌──────────────┐
                                │   Backend    │
                                │ (Flask/API)  │
                                └──────────────┘
                                       │
                    ┌──────────────────┼──────────────────┐
                    ▼                  ▼                  ▼
              ┌──────────┐      ┌──────────┐      ┌──────────┐
              │ MongoDB  │      │ BigQuery │      │ Modèle   │
              │  (NoSQL) │      │          │      │   IA     │
              └──────────┘      └──────────┘      └──────────┘
                    │                  │                  │
                    └──────────────────┼──────────────────┘
                                       ▼
                                ┌──────────────┐
                                │   Frontend   │
                                │  (React/Web) │
                                └──────────────┘
                                       │
                                       ▼
                                ┌──────────────┐
                                │   Grafana    │
                                │ (Dashboard)  │
                                └──────────────┘
```

## 📂 Structure du Projet

```
SmartAgriculture/
├── iot/                      # Simulateur de capteurs IoT
│   ├── sensors.py            # Simulation des capteurs
│   ├── mqtt_publisher.py     # Publication MQTT
│   └── config.json           # Configuration IoT
│
├── backend/                  # API Backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── api/              # Routes API
│   │   ├── models/           # Modèles de données
│   │   ├── services/         # Logique métier
│   │   └── ml_model/         # Modèle IA
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/                 # Application Web
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── services/
│   ├── package.json
│   └── Dockerfile
│
├── ml/                       # Machine Learning
│   ├── notebooks/            # Jupyter notebooks
│   ├── training/             # Scripts d'entraînement
│   ├── models/               # Modèles sauvegardés
│   └── data/                 # Données d'entraînement
│
├── infrastructure/           # Configuration Cloud et infra
│   ├── docker-compose.yml    # Orchestration locale
│   ├── kubernetes/           # Manifests K8s
│   ├── grafana/              # Config Grafana
│   └── mqtt/                 # Config MQTT Broker
│
├── docs/                     # Documentation
│   ├── architecture.md
│   ├── api.md
│   └── deployment.md
│
└── README.md
```

## 🚀 Technologies Utilisées

### IoT & Communication
- **Capteurs IoT**: Simulés (température, humidité, pH sol, luminosité)
- **Protocole**: MQTT (Mosquitto Broker)
- **Langage**: Python 3.9+

### Backend
- **Framework**: Flask ou FastAPI
- **Base de données NoSQL**: MongoDB
- **Big Data**: Google BigQuery
- **ML Framework**: Scikit-learn, TensorFlow/PyTorch

### Frontend
- **Framework**: React.js ou Vue.js
- **Visualisation**: Grafana, Chart.js/D3.js
- **UI**: Material-UI ou Tailwind CSS

### Cloud & DevOps
- **Cloud Provider**: Google Cloud Platform (GCP), AWS ou Azure
- **Conteneurisation**: Docker
- **Orchestration**: Kubernetes (optionnel)
- **CI/CD**: GitHub Actions

## 🔧 Installation et Configuration

### Prérequis
- Python 3.9+
- Node.js 16+
- Docker & Docker Compose
- MongoDB
- Compte Cloud (GCP/AWS/Azure)

### Installation Locale

1. **Cloner le repository**
```bash
git clone <votre-repo>
cd SmartAgriculture
```

2. **Lancer l'infrastructure avec Docker Compose**
```bash
docker-compose up -d
```

3. **Configurer le backend**
```bash
cd backend
pip install -r requirements.txt
python app/main.py
```

4. **Configurer le frontend**
```bash
cd frontend
npm install
npm start
```

5. **Lancer le simulateur IoT**
```bash
cd iot
python sensors.py
```

## 📊 Modèle IA - Prédiction d'Irrigation

### Caractéristiques (Features)
- Température de l'air
- Humidité du sol
- pH du sol
- Luminosité
- Historique des précipitations
- Niveau d'évapotranspiration

### Sortie (Output)
- Besoin en irrigation (0-100%)
- Recommandation d'action (Oui/Non)
- Volume d'eau recommandé (litres)

### Algorithmes
- Régression linéaire
- Random Forest
- XGBoost
- Neural Network (optionnel)

## 🌐 Déploiement Cloud

### Option 1: Google Cloud Platform
- Cloud Run (Backend API)
- Cloud Storage (Données)
- BigQuery (Analytics)
- Cloud IoT Core (Gestion IoT)

### Option 2: AWS
- EC2 (Backend)
- S3 (Stockage)
- IoT Core
- SageMaker (ML)

### Option 3: Azure
- App Service
- Cosmos DB
- IoT Hub
- Machine Learning

## 📈 Monitoring et Visualisation

### Grafana Dashboards
1. **Temps réel des capteurs**
2. **Prédictions d'irrigation**
3. **Historique des cultures**
4. **Alertes et anomalies**

## 🔐 Sécurité
- Authentification JWT pour l'API
- Certificats SSL/TLS pour MQTT
- Chiffrement des données sensibles
- Variables d'environnement pour les secrets

## 📝 TODO List

- [x] Structure du projet
- [ ] Simulateur IoT
- [ ] Configuration MQTT
- [ ] Pipeline de données
- [ ] Stockage NoSQL/BigQuery
- [ ] Dashboard Grafana
- [ ] Modèle IA
- [ ] API Backend
- [ ] Frontend Web
- [ ] Déploiement Cloud

## 👥 Contributeurs
[Votre nom]

## 📄 Licence
MIT License

---
**Projet PDS - Smart Agriculture 4.0** | Janvier 2026
