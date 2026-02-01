# 🚀 Guide de Démarrage Rapide - Smart Agriculture 4.0

## 📋 Prérequis

Avant de commencer, assurez-vous d'avoir installé:
- Python 3.9 ou supérieur
- Docker Desktop (pour Windows)
- Node.js 16+ (pour le frontend plus tard)
- Git

## 🎯 Étape 1: Préparation du Projet

### 1.1 Structure créée ✅

Le projet a été structuré avec:
- ✅ Simulateur de capteurs IoT (`iot/`)
- ✅ Backend API Flask (`backend/`)
- ✅ Configuration Docker (`infrastructure/`)
- ✅ Documentation complète

### 1.2 Fichiers importants

```
SmartAgriculture/
├── README.md                     # Documentation principale
├── iot/
│   ├── sensors.py               # Simulateur de capteurs
│   ├── mqtt_publisher.py        # Publication MQTT
│   └── requirements.txt
├── backend/
│   ├── app/                     # Code de l'API
│   ├── requirements.txt
│   ├── Dockerfile
│   └── API_GUIDE.md            # Documentation API
└── infrastructure/
    ├── docker-compose.yml       # Orchestration
    └── mqtt/mosquitto.conf      # Config MQTT
```

---

## 🔧 Étape 2: Installation de l'Infrastructure

### 2.1 Démarrer Docker Desktop

1. Ouvrir Docker Desktop sur Windows
2. Attendre qu'il soit complètement démarré

### 2.2 Lancer l'infrastructure

Ouvrir PowerShell dans le dossier `SmartAgriculture`:

```powershell
cd infrastructure
docker-compose up -d
```

Cela va démarrer:
- 🟢 **Mosquitto** (Broker MQTT) sur le port 1883
- 🟢 **MongoDB** (Base de données) sur le port 27017
- 🟢 **Grafana** (Visualisation) sur le port 3000

### 2.3 Vérifier que tout fonctionne

```powershell
docker ps
```

Vous devriez voir 3 conteneurs en cours d'exécution.

---

## 🐍 Étape 3: Configuration du Backend

### 3.1 Créer un environnement virtuel Python

```powershell
cd ..\backend
python -m venv venv
```

### 3.2 Activer l'environnement virtuel

```powershell
.\venv\Scripts\activate
```

Vous devriez voir `(venv)` au début de votre ligne de commande.

### 3.3 Installer les dépendances

```powershell
pip install -r requirements.txt
```

### 3.4 Créer le fichier de configuration

```powershell
cp .env.example .env
```

Le fichier `.env` est déjà configuré pour fonctionner avec Docker.

---

## 📡 Étape 4: Démarrer les Capteurs IoT

Ouvrir un **nouveau terminal PowerShell** dans le dossier `SmartAgriculture`:

### 4.1 Installer les dépendances IoT

```powershell
cd iot
pip install -r requirements.txt
```

### 4.2 Tester le simulateur (optionnel)

```powershell
python sensors.py
```

Appuyer sur `Ctrl+C` pour arrêter après quelques secondes.

---

## 🚀 Étape 5: Lancer l'Application Complète

### 5.1 Terminal 1 - Backend API

```powershell
cd backend
.\venv\Scripts\activate
python app/main.py
```

Vous devriez voir:
```
🌾 Smart Agriculture API démarrée
🌐 URL: http://0.0.0.0:5000
```

### 5.2 Terminal 2 - Capteurs IoT

Dans un nouveau terminal:

```powershell
cd iot
python mqtt_publisher.py
```

Vous devriez voir:
```
🌾 Démarrage du publisher MQTT des capteurs agricoles
✓ Connecté au broker MQTT
📤 Publié: sensor_001 -> agriculture/sensors/sensor_001/data
```

---

## ✅ Étape 6: Vérifier que Tout Fonctionne

### 6.1 Tester l'API

Ouvrir votre navigateur et aller sur:
- http://localhost:5000 → Page d'accueil de l'API
- http://localhost:5000/api/sensors → Liste des capteurs
- http://localhost:5000/api/dashboard/overview → Vue d'ensemble

### 6.2 Tester avec PowerShell

```powershell
# Liste des capteurs
curl http://localhost:5000/api/sensors

# Dernière lecture d'un capteur
curl http://localhost:5000/api/sensors/sensor_001/latest

# Vue d'ensemble du dashboard
curl http://localhost:5000/api/dashboard/overview

# Prédiction d'irrigation
curl -X POST http://localhost:5000/api/predictions/irrigation/sensor/sensor_001
```

### 6.3 Accéder à Grafana

1. Ouvrir http://localhost:3000
2. Login: `admin` / Password: `admin123`
3. Configuration des dashboards (voir section suivante)

---

## 📊 Prochaines Étapes

### ✅ Complété
- [x] Infrastructure Docker
- [x] Simulateur de capteurs IoT
- [x] Backend API avec Flask
- [x] Collecte de données MQTT → MongoDB
- [x] Endpoints API pour capteurs et prédictions

### 🔄 À Faire

1. **Configuration Grafana**
   - Connecter MongoDB comme source de données
   - Créer des dashboards de visualisation

2. **Amélioration du Modèle IA**
   - Collecter des données historiques
   - Entraîner un vrai modèle ML (Random Forest, XGBoost)
   - Remplacer les règles simples par le modèle entraîné

3. **Intégration BigQuery**
   - Configurer un compte Google Cloud
   - Créer un dataset BigQuery
   - Ajouter un pipeline de données vers BigQuery

4. **Frontend Web**
   - Créer une application React/Vue.js
   - Interface de monitoring en temps réel
   - Graphiques et visualisations

5. **Déploiement Cloud**
   - Préparer pour GCP/AWS/Azure
   - Configuration CI/CD
   - Déploiement en production

---

## 🐛 Résolution de Problèmes

### Problème: Docker n'est pas reconnu
**Solution**: Installer Docker Desktop et redémarrer le terminal

### Problème: Port 27017 déjà utilisé
**Solution**: 
```powershell
# Arrêter MongoDB local s'il est installé
net stop MongoDB
```

### Problème: Erreur de connexion MQTT
**Solution**:
```powershell
# Vérifier que Mosquitto est démarré
docker ps | Select-String mosquitto

# Redémarrer si nécessaire
docker restart mqtt-broker
```

### Problème: Module Python non trouvé
**Solution**:
```powershell
# Réactiver l'environnement virtuel
cd backend
.\venv\Scripts\activate
pip install -r requirements.txt
```

---

## 📚 Documentation Supplémentaire

- **README.md** - Vue d'ensemble du projet
- **backend/API_GUIDE.md** - Guide détaillé de l'API
- **docs/** - Documentation technique (à venir)

---

## 🎓 Apprentissage

Ce projet couvre:
- 🌐 **IoT**: Capteurs, MQTT, telemetry
- 💾 **Big Data**: MongoDB, BigQuery
- 🤖 **IA/ML**: Modèles de prédiction, scikit-learn
- ☁️ **Cloud**: Docker, Kubernetes, GCP/AWS
- 🎨 **Web**: API REST, Frontend moderne
- 📊 **Visualisation**: Grafana, dashboards

---

## 💡 Conseils

1. **Démarrez simple**: Commencez par faire fonctionner l'infrastructure de base
2. **Testez régulièrement**: Vérifiez que chaque composant fonctionne avant de passer au suivant
3. **Lisez les logs**: Les messages d'erreur sont vos amis
4. **Documentez**: Notez ce que vous faites pour votre rapport de projet
5. **Itérez**: Améliorez progressivement chaque composant

---

## 📞 Support

Si vous rencontrez des problèmes:
1. Vérifiez les logs de chaque service
2. Consultez la documentation
3. Recherchez l'erreur en ligne
4. Demandez de l'aide en décrivant précisément le problème

---

**Bon développement ! 🚀🌾**
