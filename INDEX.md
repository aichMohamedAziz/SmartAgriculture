# 📑 Index de la Documentation - Smart Agriculture 4.0

## 📖 Guide de Navigation

Bienvenue dans le projet Smart Agriculture 4.0 ! Ce fichier vous aide à naviguer dans toute la documentation.

---

## 🚀 Démarrage Rapide

Pour commencer immédiatement:

1. 📄 **[README.md](README.md)** - Vue d'ensemble complète du projet
2. 🎯 **[QUICK_START.md](QUICK_START.md)** - Guide de démarrage pas à pas
3. ⚡ **[COMMANDS.md](COMMANDS.md)** - Commandes rapides pour lancer le projet

---

## 📚 Documentation par Catégorie

### 🏗️ Architecture & Planification

| Document | Description | Priorité |
|----------|-------------|----------|
| [README.md](README.md) | Vue d'ensemble, architecture, technologies | ⭐⭐⭐ |
| [docs/PROJECT_PLAN.md](docs/PROJECT_PLAN.md) | Plan de réalisation en 8 phases | ⭐⭐⭐ |
| [COMMANDS.md](COMMANDS.md) | Référence rapide des commandes | ⭐⭐⭐ |

### 🚀 Installation & Configuration

| Document | Description | Priorité |
|----------|-------------|----------|
| [QUICK_START.md](QUICK_START.md) | Installation complète étape par étape | ⭐⭐⭐ |
| [backend/.env.example](backend/.env.example) | Configuration des variables d'environnement | ⭐⭐⭐ |

### 📡 IoT & Capteurs

| Document | Description | Priorité |
|----------|-------------|----------|
| [iot/sensors.py](iot/sensors.py) | Simulateur de capteurs agricoles | ⭐⭐⭐ |
| [iot/mqtt_publisher.py](iot/mqtt_publisher.py) | Publication MQTT des données | ⭐⭐⭐ |
| [infrastructure/mqtt/mosquitto.conf](infrastructure/mqtt/mosquitto.conf) | Configuration du broker MQTT | ⭐⭐ |

### 🔧 Backend & API

| Document | Description | Priorité |
|----------|-------------|----------|
| [backend/API_GUIDE.md](backend/API_GUIDE.md) | Documentation complète de l'API | ⭐⭐⭐ |
| [backend/app/main.py](backend/app/main.py) | Point d'entrée de l'application | ⭐⭐⭐ |
| [backend/app/api/sensors.py](backend/app/api/sensors.py) | Endpoints pour les capteurs | ⭐⭐ |
| [backend/app/api/predictions.py](backend/app/api/predictions.py) | Endpoints pour les prédictions | ⭐⭐ |
| [backend/app/api/dashboard.py](backend/app/api/dashboard.py) | Endpoints pour le dashboard | ⭐⭐ |

### 🤖 Machine Learning

| Document | Description | Priorité |
|----------|-------------|----------|
| [ml/ML_MODEL_GUIDE.md](ml/ML_MODEL_GUIDE.md) | Guide complet du modèle ML | ⭐⭐⭐ |
| [ml/notebooks/NOTEBOOK_GUIDE.md](ml/notebooks/NOTEBOOK_GUIDE.md) | Guide pour les notebooks Jupyter | ⭐⭐ |
| [backend/app/services/ml_service.py](backend/app/services/ml_service.py) | Service de prédiction ML | ⭐⭐ |

### 📊 Visualisation & Monitoring

| Document | Description | Priorité |
|----------|-------------|----------|
| [infrastructure/grafana/GRAFANA_SETUP.md](infrastructure/grafana/GRAFANA_SETUP.md) | Configuration de Grafana | ⭐⭐ |

### ☁️ Cloud & BigQuery

| Document | Description | Priorité |
|----------|-------------|----------|
| [docs/BIGQUERY_INTEGRATION.md](docs/BIGQUERY_INTEGRATION.md) | Guide d'intégration BigQuery | ⭐⭐ |

### 🎓 Apprentissage

| Document | Description | Priorité |
|----------|-------------|----------|
| [docs/LEARNING_RESOURCES.md](docs/LEARNING_RESOURCES.md) | Ressources d'apprentissage | ⭐⭐⭐ |

### 🐳 Infrastructure

| Document | Description | Priorité |
|----------|-------------|----------|
| [infrastructure/docker-compose.yml](infrastructure/docker-compose.yml) | Orchestration Docker | ⭐⭐⭐ |
| [backend/Dockerfile](backend/Dockerfile) | Image Docker du backend | ⭐⭐ |

---

## 🗂️ Structure Complète du Projet

```
SmartAgriculture/
│
├── 📄 README.md                          # Documentation principale
├── 📄 QUICK_START.md                    # Guide de démarrage
├── 📄 COMMANDS.md                       # Commandes rapides
├── 📄 INDEX.md                          # Ce fichier
├── 📄 .gitignore                        # Fichiers ignorés par Git
│
├── 📁 iot/                              # Module IoT & Capteurs
│   ├── sensors.py                       # Simulateur de capteurs
│   ├── mqtt_publisher.py                # Publication MQTT
│   └── requirements.txt                 # Dépendances Python IoT
│
├── 📁 backend/                          # API Backend
│   ├── 📁 app/                          # Code de l'application
│   │   ├── __init__.py
│   │   ├── main.py                      # Point d'entrée Flask
│   │   ├── 📁 api/                      # Routes API
│   │   │   ├── __init__.py
│   │   │   ├── sensors.py               # API capteurs
│   │   │   ├── predictions.py           # API prédictions
│   │   │   └── dashboard.py             # API dashboard
│   │   └── 📁 services/                 # Services métier
│   │       ├── __init__.py
│   │       ├── database.py              # Service MongoDB
│   │       ├── mqtt_subscriber.py       # Subscriber MQTT
│   │       └── ml_service.py            # Service ML
│   ├── requirements.txt                 # Dépendances Python
│   ├── Dockerfile                       # Image Docker
│   ├── .env.example                     # Variables d'environnement
│   └── API_GUIDE.md                     # Documentation API
│
├── 📁 ml/                               # Machine Learning
│   ├── 📁 notebooks/                    # Jupyter Notebooks
│   │   └── NOTEBOOK_GUIDE.md           # Guide des notebooks
│   ├── 📁 models/                       # Modèles sauvegardés
│   ├── 📁 training/                     # Scripts d'entraînement
│   ├── 📁 data/                         # Données d'entraînement
│   └── ML_MODEL_GUIDE.md               # Guide du modèle ML
│
├── 📁 infrastructure/                   # Infrastructure & Config
│   ├── docker-compose.yml              # Orchestration Docker
│   ├── 📁 mqtt/                         # Configuration MQTT
│   │   └── mosquitto.conf              # Config Mosquitto
│   └── 📁 grafana/                      # Configuration Grafana
│       └── GRAFANA_SETUP.md            # Guide Grafana
│
├── 📁 frontend/                         # Frontend Web (à créer)
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── Dockerfile
│
└── 📁 docs/                             # Documentation technique
    ├── PROJECT_PLAN.md                 # Plan de réalisation
    ├── BIGQUERY_INTEGRATION.md         # Guide BigQuery
    └── LEARNING_RESOURCES.md           # Ressources d'apprentissage
```

---

## 🎯 Parcours Recommandé

### Pour Débuter (Jour 1)

1. Lire [README.md](README.md) - 10 min
2. Suivre [QUICK_START.md](QUICK_START.md) - 30 min
3. Tester avec [COMMANDS.md](COMMANDS.md) - 15 min
4. Explorer [backend/API_GUIDE.md](backend/API_GUIDE.md) - 20 min

**Total**: ~1h15 pour être opérationnel

### Pour Développer (Semaine 1-2)

1. Comprendre le [PROJECT_PLAN.md](docs/PROJECT_PLAN.md)
2. Étudier le code IoT dans [iot/](iot/)
3. Analyser le backend dans [backend/app/](backend/app/)
4. Lire le [ML_MODEL_GUIDE.md](ml/ML_MODEL_GUIDE.md)

### Pour Approfondir (Semaine 3+)

1. Implémenter le modèle ML (voir [NOTEBOOK_GUIDE.md](ml/notebooks/NOTEBOOK_GUIDE.md))
2. Configurer Grafana (voir [GRAFANA_SETUP.md](infrastructure/grafana/GRAFANA_SETUP.md))
3. Intégrer BigQuery (voir [BIGQUERY_INTEGRATION.md](docs/BIGQUERY_INTEGRATION.md))
4. Utiliser les [LEARNING_RESOURCES.md](docs/LEARNING_RESOURCES.md)

---

## 📖 Documentation par Niveau

### 🟢 Niveau Débutant

Ces documents ne nécessitent pas de connaissances préalables:

- [README.md](README.md)
- [QUICK_START.md](QUICK_START.md)
- [COMMANDS.md](COMMANDS.md)
- [docs/LEARNING_RESOURCES.md](docs/LEARNING_RESOURCES.md)

### 🟡 Niveau Intermédiaire

Nécessite des bases en Python/Web:

- [backend/API_GUIDE.md](backend/API_GUIDE.md)
- [iot/sensors.py](iot/sensors.py)
- [infrastructure/grafana/GRAFANA_SETUP.md](infrastructure/grafana/GRAFANA_SETUP.md)
- [docs/PROJECT_PLAN.md](docs/PROJECT_PLAN.md)

### 🔴 Niveau Avancé

Nécessite une bonne compréhension technique:

- [ml/ML_MODEL_GUIDE.md](ml/ML_MODEL_GUIDE.md)
- [docs/BIGQUERY_INTEGRATION.md](docs/BIGQUERY_INTEGRATION.md)
- [backend/app/services/](backend/app/services/)

---

## 🔍 Recherche Rapide

### Par Technologie

- **Python**: Tous les fichiers `.py`
- **MQTT**: [iot/](iot/), [infrastructure/mqtt/](infrastructure/mqtt/)
- **MongoDB**: [backend/app/services/database.py](backend/app/services/database.py)
- **Flask**: [backend/app/](backend/app/)
- **Machine Learning**: [ml/](ml/), [backend/app/services/ml_service.py](backend/app/services/ml_service.py)
- **Docker**: [infrastructure/docker-compose.yml](infrastructure/docker-compose.yml), fichiers `Dockerfile`
- **Grafana**: [infrastructure/grafana/](infrastructure/grafana/)
- **BigQuery**: [docs/BIGQUERY_INTEGRATION.md](docs/BIGQUERY_INTEGRATION.md)

### Par Fonctionnalité

- **Capteurs IoT**: [iot/sensors.py](iot/sensors.py)
- **Collecte de données**: [iot/mqtt_publisher.py](iot/mqtt_publisher.py), [backend/app/services/mqtt_subscriber.py](backend/app/services/mqtt_subscriber.py)
- **API REST**: [backend/app/api/](backend/app/api/)
- **Prédictions**: [backend/app/services/ml_service.py](backend/app/services/ml_service.py), [backend/app/api/predictions.py](backend/app/api/predictions.py)
- **Visualisation**: [infrastructure/grafana/](infrastructure/grafana/)
- **Dashboard**: [backend/app/api/dashboard.py](backend/app/api/dashboard.py)

### Par Problème

- **Installation**: [QUICK_START.md](QUICK_START.md)
- **Commandes**: [COMMANDS.md](COMMANDS.md)
- **Erreurs API**: [backend/API_GUIDE.md](backend/API_GUIDE.md)
- **Problèmes ML**: [ml/ML_MODEL_GUIDE.md](ml/ML_MODEL_GUIDE.md)
- **Apprentissage**: [docs/LEARNING_RESOURCES.md](docs/LEARNING_RESOURCES.md)

---

## 📊 État d'Avancement

### ✅ Complété (Phase 1)

- [x] Structure du projet
- [x] Documentation de base
- [x] Simulateur IoT
- [x] Backend API Flask
- [x] Collecte de données MQTT → MongoDB
- [x] Système de prédiction simple
- [x] Configuration Docker

### 🔄 En Cours / À Faire

- [ ] Développement du modèle ML avancé
- [ ] Configuration Grafana
- [ ] Intégration BigQuery
- [ ] Frontend Web
- [ ] Déploiement Cloud
- [ ] Application mobile (optionnel)

Voir [PROJECT_PLAN.md](docs/PROJECT_PLAN.md) pour le détail.

---

## 🆘 Besoin d'Aide ?

### Problème d'Installation
→ Consultez [QUICK_START.md](QUICK_START.md) section "Résolution de Problèmes"

### Problème de Code
1. Vérifiez le document correspondant dans cet index
2. Consultez [docs/LEARNING_RESOURCES.md](docs/LEARNING_RESOURCES.md)
3. Cherchez dans Stack Overflow

### Problème de Compréhension
→ Commencez par [README.md](README.md), puis [docs/LEARNING_RESOURCES.md](docs/LEARNING_RESOURCES.md)

---

## 📝 Contribuer à la Documentation

Si vous ajoutez un nouveau fichier ou document:

1. Mettez à jour cet INDEX.md
2. Ajoutez une référence dans le README.md si pertinent
3. Utilisez un format Markdown cohérent
4. Ajoutez des émojis pour la lisibilité 🎯

---

## 🎓 Glossaire des Abréviations

- **PDS**: Projet de Développement Spécialisé
- **IoT**: Internet of Things (Internet des Objets)
- **MQTT**: Message Queuing Telemetry Transport
- **API**: Application Programming Interface
- **REST**: Representational State Transfer
- **ML**: Machine Learning
- **NoSQL**: Not Only SQL
- **GCP**: Google Cloud Platform
- **CI/CD**: Continuous Integration / Continuous Deployment

---

## 🔗 Liens Externes Importants

- [Documentation Flask](https://flask.palletsprojects.com/)
- [Documentation MongoDB](https://docs.mongodb.com/)
- [Documentation MQTT](https://mqtt.org/)
- [Documentation Scikit-learn](https://scikit-learn.org/)
- [Documentation Google Cloud](https://cloud.google.com/docs)
- [Documentation Grafana](https://grafana.com/docs/)

---

## 📅 Dernière Mise à Jour

**Date**: 20 Janvier 2026  
**Version du Projet**: 1.0.0  
**Phase Actuelle**: Phase 1 complétée ✅

---

**Bonne navigation dans le projet ! 🚀🌾**

_Pour toute question, commencez par consulter la documentation appropriée dans cet index._
