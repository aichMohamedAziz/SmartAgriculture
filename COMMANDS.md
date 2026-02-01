# 🎯 Commandes Rapides - Smart Agriculture 4.0

## 🚀 Démarrage Complet (3 étapes)

### 1️⃣ Lancer l'Infrastructure Docker
```powershell
cd infrastructure
docker-compose up -d
```
**Résultat**: MongoDB + MQTT + Grafana démarrés

---

### 2️⃣ Lancer le Backend API
```powershell
# Ouvrir un nouveau terminal
cd backend
.\venv\Scripts\activate  # Si l'env n'existe pas: python -m venv venv
pip install -r requirements.txt
python app/main.py
```
**Résultat**: API disponible sur http://localhost:5000

---

### 3️⃣ Lancer les Capteurs IoT
```powershell
# Ouvrir un nouveau terminal
cd iot
pip install -r requirements.txt
python mqtt_publisher.py
```
**Résultat**: Capteurs envoient des données toutes les 10 secondes

---

## 📊 Tests Rapides

### Vérifier l'API
```powershell
# Page d'accueil
curl http://localhost:5000

# Liste des capteurs
curl http://localhost:5000/api/sensors

# Dernière lecture
curl http://localhost:5000/api/sensors/sensor_001/latest

# Dashboard
curl http://localhost:5000/api/dashboard/overview

# Prédiction d'irrigation
curl -X POST http://localhost:5000/api/predictions/irrigation/sensor/sensor_001
```

### Accès Grafana
- URL: http://localhost:3000
- User: `admin`
- Pass: `admin123`

---

## 🛑 Arrêter Tout

### Arrêter les capteurs
`Ctrl+C` dans le terminal des capteurs

### Arrêter le backend
`Ctrl+C` dans le terminal du backend

### Arrêter Docker
```powershell
cd infrastructure
docker-compose down
```

---

## 🔄 Redémarrer Après Arrêt

```powershell
# 1. Docker
cd infrastructure
docker-compose start

# 2. Backend (dans un nouveau terminal)
cd backend
.\venv\Scripts\activate
python app/main.py

# 3. Capteurs (dans un nouveau terminal)
cd iot
python mqtt_publisher.py
```

---

## 📁 Structure Créée

```
SmartAgriculture/
├── 📄 README.md                    # Documentation principale
├── 📄 QUICK_START.md              # Guide de démarrage détaillé
├── 📄 COMMANDS.md                 # Ce fichier - commandes rapides
│
├── 📁 iot/                        # Capteurs IoT
│   ├── sensors.py                 # Simulateur de capteurs
│   ├── mqtt_publisher.py          # Publication MQTT
│   └── requirements.txt           # Dépendances Python IoT
│
├── 📁 backend/                    # API Backend
│   ├── app/
│   │   ├── main.py               # Point d'entrée de l'API
│   │   ├── api/                  # Routes API
│   │   │   ├── sensors.py        # Endpoints capteurs
│   │   │   ├── predictions.py    # Endpoints prédictions
│   │   │   └── dashboard.py      # Endpoints dashboard
│   │   └── services/             # Services
│   │       ├── database.py       # Connexion MongoDB
│   │       ├── mqtt_subscriber.py # Réception MQTT
│   │       └── ml_service.py     # Prédictions ML
│   ├── requirements.txt          # Dépendances Python Backend
│   ├── Dockerfile                # Image Docker backend
│   ├── .env.example              # Variables d'environnement
│   └── API_GUIDE.md             # Documentation API détaillée
│
├── 📁 infrastructure/             # Configuration Infrastructure
│   ├── docker-compose.yml        # Orchestration Docker
│   └── mqtt/
│       └── mosquitto.conf        # Configuration MQTT
│
├── 📁 ml/                        # Machine Learning
│   └── ML_MODEL_GUIDE.md        # Guide du modèle ML
│
├── 📁 docs/                      # Documentation
│   └── PROJECT_PLAN.md          # Plan de réalisation complet
│
└── .gitignore                    # Fichiers à ignorer
```

---

## 🎯 Prochaines Étapes

1. ✅ Infrastructure fonctionnelle → **FAIT**
2. ✅ Capteurs IoT simulés → **FAIT**
3. ✅ Backend API → **FAIT**
4. ⏳ Développer le modèle ML → **À FAIRE**
5. ⏳ Créer les dashboards Grafana → **À FAIRE**
6. ⏳ Intégrer BigQuery → **À FAIRE**
7. ⏳ Créer le frontend web → **À FAIRE**
8. ⏳ Déployer sur le Cloud → **À FAIRE**

**Voir [PROJECT_PLAN.md](docs/PROJECT_PLAN.md) pour le planning détaillé**

---

## 🐛 Résolution Rapide de Problèmes

### Docker n'est pas reconnu
```powershell
# Installer Docker Desktop pour Windows
# https://www.docker.com/products/docker-desktop
```

### Port déjà utilisé (MongoDB 27017)
```powershell
# Vérifier ce qui utilise le port
netstat -ano | findstr :27017

# Tuer le processus si nécessaire
taskkill /PID <PID> /F
```

### Module Python non trouvé
```powershell
# Réinstaller les dépendances
cd backend
pip install -r requirements.txt
```

### Erreur de connexion MQTT
```powershell
# Vérifier que Mosquitto tourne
docker ps | Select-String mosquitto

# Redémarrer si nécessaire
docker restart mqtt-broker
```

### Erreur MongoDB
```powershell
# Vérifier les logs MongoDB
docker logs mongodb

# Redémarrer si nécessaire
docker restart mongodb
```

---

## 📚 Documentation Complète

- **[README.md](README.md)** - Vue d'ensemble du projet
- **[QUICK_START.md](QUICK_START.md)** - Guide de démarrage détaillé
- **[backend/API_GUIDE.md](backend/API_GUIDE.md)** - Documentation API complète
- **[ml/ML_MODEL_GUIDE.md](ml/ML_MODEL_GUIDE.md)** - Guide du modèle ML
- **[docs/PROJECT_PLAN.md](docs/PROJECT_PLAN.md)** - Plan de réalisation

---

## 🎓 Liens Utiles

### Technologies
- [Flask Documentation](https://flask.palletsprojects.com/)
- [MQTT Protocol](https://mqtt.org/)
- [MongoDB Documentation](https://docs.mongodb.com/)
- [Grafana Documentation](https://grafana.com/docs/)
- [Docker Documentation](https://docs.docker.com/)
- [Scikit-learn](https://scikit-learn.org/)

### Tutoriels
- [IoT with MQTT](https://www.hivemq.com/mqtt-essentials/)
- [Flask REST API Tutorial](https://blog.miguelgrinberg.com/post/designing-a-restful-api-with-python-and-flask)
- [MongoDB with Python](https://realpython.com/introduction-to-mongodb-and-python/)
- [Machine Learning for Agriculture](https://towardsdatascience.com/tagged/agriculture)

---

**Créé le**: 20 Janvier 2026  
**Version**: 1.0.0  
**Projet**: Smart Agriculture 4.0 - PDS

---

_Pour toute question, consultez d'abord la documentation complète !_ 📖
