# 🔧 Guide de Démarrage SANS Docker - Smart Agriculture 4.0

## 🎯 Solutions Alternatives

Si vous ne pouvez pas utiliser Docker Desktop (restrictions d'administrateur), voici comment continuer :

---

## ✅ Option 1: Installation Locale Simple (Recommandée)

### Étape 1: Installer MongoDB Localement

#### Windows sans privilèges admin
Utilisez **MongoDB Cloud Atlas** (gratuit) :

1. **Créer un compte gratuit**
   - Aller sur https://www.mongodb.com/cloud/atlas/register
   - S'inscrire gratuitement (pas besoin de carte bancaire)

2. **Créer un cluster gratuit**
   - Choisir "Shared" (Free Tier)
   - Choisir une région proche (ex: Europe)
   - Cluster name: "SmartAgriculture"
   - Cliquer "Create Cluster" (création: ~5 minutes)

3. **Configurer l'accès**
   - Database Access > Add New Database User
     - Username: `smartagri`
     - Password: `smartagri123` (notez-le)
     - Role: "Atlas admin"
   
   - Network Access > Add IP Address
     - Cliquer "Allow Access from Anywhere" (0.0.0.0/0)
     - Confirmer

4. **Obtenir l'URL de connexion**
   - Cliquer sur "Connect" sur votre cluster
   - Choisir "Connect your application"
   - Copier l'URL (format: `mongodb+srv://...`)

5. **Configurer le backend**
   Modifier `backend/.env`:
   ```env
   MONGODB_URI=mongodb+srv://smartagri:smartagri123@smartagriculture.xxxxx.mongodb.net/agriculture?retryWrites=true&w=majority
   ```

---

### Étape 2: Installer Mosquitto MQTT

#### Option A: Mosquitto Portable (sans admin)

1. **Télécharger Mosquitto**
   - Aller sur https://mosquitto.org/download/
   - Télécharger "mosquitto-X.X.X-install-windows-x64.exe"
   - Si l'installation échoue (admin requis), passez à l'Option B

#### Option B: Utiliser un Broker MQTT Cloud (Gratuit)

**HiveMQ Cloud** (recommandé, sans installation) :

1. **Créer un compte**
   - Aller sur https://console.hivemq.cloud/
   - S'inscrire gratuitement

2. **Créer un cluster gratuit**
   - Cliquer "Create new cluster"
   - Choisir "Free" plan
   - Nom: "SmartAgri"
   - Créer

3. **Obtenir les infos de connexion**
   - Noter l'URL (ex: `xxxxx.s1.eu.hivemq.cloud`)
   - Port: `8883` (SSL) ou `1883` (non-SSL)
   - Créer des credentials dans "Access Management"

4. **Configurer vos scripts**
   
   Dans `backend/.env`:
   ```env
   MQTT_BROKER=xxxxx.s1.eu.hivemq.cloud
   MQTT_PORT=8883
   MQTT_USERNAME=votre_username
   MQTT_PASSWORD=votre_password
   ```
   
   Dans `iot/mqtt_publisher.py`, modifier:
   ```python
   # Configuration du broker MQTT
   BROKER_ADDRESS = "xxxxx.s1.eu.hivemq.cloud"
   BROKER_PORT = 8883
   
   # Ajouter après la création du client
   publisher = MQTTPublisher(BROKER_ADDRESS, BROKER_PORT)
   publisher.client.username_pw_set("votre_username", "votre_password")
   publisher.client.tls_set()  # Pour SSL
   ```

#### Option C: Mosquitto Test Server (Public, aucune config)

Pour les tests rapides uniquement:
```env
MQTT_BROKER=test.mosquitto.org
MQTT_PORT=1883
```

⚠️ **Attention**: Ce serveur est public, ne pas utiliser pour des données sensibles.

---

### Étape 3: Ignorer Grafana pour l'instant

Grafana peut attendre. Concentrez-vous d'abord sur :
1. ✅ Faire fonctionner l'IoT
2. ✅ Collecter les données
3. ✅ Tester l'API

Vous pourrez visualiser les données plus tard via :
- L'API REST (JSON)
- Un frontend web simple
- Excel/Python pour l'analyse

---

## 🚀 Démarrage avec la Config Cloud

### 1. Configurer le Backend

```powershell
cd backend

# Créer l'environnement virtuel (pas besoin d'admin)
python -m venv venv

# Activer
.\venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Copier et modifier .env
copy .env.example .env
notepad .env  # Modifier avec vos URLs cloud
```

Contenu de `.env` avec services cloud:
```env
# Flask
FLASK_ENV=development
SECRET_KEY=dev-secret-key
FLASK_HOST=0.0.0.0
FLASK_PORT=5000

# MongoDB Atlas
MONGODB_URI=mongodb+srv://smartagri:smartagri123@cluster0.xxxxx.mongodb.net/agriculture?retryWrites=true&w=majority
MONGODB_DB_NAME=agriculture

# HiveMQ Cloud (ou autre)
MQTT_BROKER=xxxxx.s1.eu.hivemq.cloud
MQTT_PORT=8883
MQTT_USERNAME=votre_username
MQTT_PASSWORD=votre_password
MQTT_TOPIC_SENSORS=agriculture/sensors/#

# BigQuery (optionnel pour l'instant)
BIGQUERY_ENABLED=false

# API Configuration
API_VERSION=v1
CORS_ORIGINS=*

# Logging
LOG_LEVEL=INFO
```

### 2. Lancer le Backend

```powershell
cd backend
.\venv\Scripts\activate
python app/main.py
```

Vous devriez voir:
```
🌾 Smart Agriculture API démarrée
🌐 URL: http://0.0.0.0:5000
✓ Connecté à MongoDB: agriculture
✓ MQTT Subscriber connecté au broker
```

### 3. Lancer les Capteurs IoT

**Nouveau terminal PowerShell:**

```powershell
cd iot

# Installer les dépendances (si pas déjà fait)
pip install -r requirements.txt

# Modifier mqtt_publisher.py pour le cloud
notepad mqtt_publisher.py
```

Modifier la section `main()` dans `mqtt_publisher.py`:
```python
def main():
    """Fonction principale"""
    # Configuration du broker MQTT Cloud
    BROKER_ADDRESS = "xxxxx.s1.eu.hivemq.cloud"  # Votre URL HiveMQ
    BROKER_PORT = 8883  # Port SSL
    PUBLISH_INTERVAL = 10  # secondes
    
    publisher = MQTTPublisher(BROKER_ADDRESS, BROKER_PORT)
    
    # Ajouter l'authentification si nécessaire
    publisher.client.username_pw_set("votre_username", "votre_password")
    publisher.client.tls_set()  # Pour la connexion SSL
    
    publisher.run(PUBLISH_INTERVAL)
```

Lancer:
```powershell
python mqtt_publisher.py
```

---

## 🧪 Tester que Tout Fonctionne

### Test 1: Vérifier MongoDB Cloud

Ouvrir le navigateur:
- Aller sur MongoDB Atlas
- Database > Collections
- Vous devriez voir la base `agriculture` avec des données

### Test 2: Tester l'API

```powershell
# Page d'accueil
curl http://localhost:5000

# Liste des capteurs (attendre ~30 secondes après le démarrage)
curl http://localhost:5000/api/sensors

# Dernière lecture
curl http://localhost:5000/api/sensors/sensor_001/latest

# Dashboard overview
curl http://localhost:5000/api/dashboard/overview
```

### Test 3: Vérifier les Données

Navigateur → http://localhost:5000/api/sensors

Vous devriez voir du JSON avec les capteurs.

---

## 📊 Visualiser les Données sans Grafana

### Option 1: API REST directement

Utilisez votre navigateur ou Postman:
- http://localhost:5000/api/sensors
- http://localhost:5000/api/dashboard/realtime

### Option 2: Export Excel

Créer un script `export_to_excel.py` dans `backend/`:

```python
import pandas as pd
from app.services.database import get_collection

# Récupérer les données
collection = get_collection('sensor_readings')
data = list(collection.find().limit(1000))

# Créer un DataFrame
df = pd.DataFrame(data)

# Extraire les valeurs
df['temperature'] = df['readings'].apply(lambda x: x['temperature']['value'])
df['humidity'] = df['readings'].apply(lambda x: x['soil_humidity']['value'])
df['ph'] = df['readings'].apply(lambda x: x['soil_ph']['value'])

# Exporter vers Excel
df[['sensor_id', 'location', 'timestamp', 'temperature', 'humidity', 'ph']].to_excel(
    'sensor_data.xlsx', 
    index=False
)

print("✓ Données exportées dans sensor_data.xlsx")
```

Lancer:
```powershell
cd backend
pip install pandas openpyxl
python export_to_excel.py
```

### Option 3: Graphiques Python simple

Créer `visualize.py`:

```python
import matplotlib.pyplot as plt
import pandas as pd
from app.services.database import get_collection
from datetime import datetime

collection = get_collection('sensor_readings')
data = list(collection.find().limit(100))

df = pd.DataFrame(data)
df['temperature'] = df['readings'].apply(lambda x: x['temperature']['value'])
df['humidity'] = df['readings'].apply(lambda x: x['soil_humidity']['value'])

# Créer des graphiques
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

ax1.plot(df['temperature'], label='Température (°C)')
ax1.set_title('Température des Capteurs')
ax1.legend()

ax2.plot(df['humidity'], label='Humidité (%)', color='blue')
ax2.set_title('Humidité du Sol')
ax2.legend()

plt.tight_layout()
plt.savefig('sensor_graphs.png')
print("✓ Graphiques sauvegardés dans sensor_graphs.png")
```

---

## 📱 Option 2: Développement Sur PC Personnel

Si vous avez un PC personnel à la maison:

1. **Copier le projet** sur une clé USB
2. **Installer Docker Desktop** sur votre PC perso
3. **Développer le weekend** avec Docker
4. **Synchroniser** avec GitHub/USB pour le PC de travail

---

## 🌐 Option 3: Utiliser GitHub Codespaces (Gratuit)

GitHub offre des environnements cloud gratuits:

1. **Créer un repo GitHub**
   ```powershell
   cd c:\Users\maaich\Desktop\PDS\SmartAgriculture
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. **Push sur GitHub**
   - Créer un repo sur https://github.com
   - Push votre code

3. **Utiliser Codespaces**
   - Sur GitHub, cliquer sur "Code" > "Codespaces"
   - Créer un Codespace (gratuit: 60h/mois)
   - VS Code dans le navigateur avec Docker inclus !

---

## ✅ Résumé: Configuration Sans Docker

### Services Cloud Gratuits à Utiliser

| Service | Alternative Cloud | Installation Requise |
|---------|------------------|---------------------|
| MongoDB | MongoDB Atlas | ❌ Non (cloud) |
| MQTT | HiveMQ Cloud | ❌ Non (cloud) |
| Grafana | Ignore pour l'instant | ❌ |

### Avantages de cette Approche

- ✅ Pas besoin de droits admin
- ✅ Fonctionne sur n'importe quel PC
- ✅ Accessible de partout
- ✅ Services professionnels gratuits
- ✅ Sauvegarde automatique des données

### Limitations

- ⚠️ Dépend d'Internet
- ⚠️ Limites du Free Tier (suffisantes pour le projet)
- ⚠️ Latence légèrement plus élevée

---

## 🚀 Commandes de Démarrage Finales

```powershell
# Terminal 1 - Backend
cd backend
.\venv\Scripts\activate
python app/main.py

# Terminal 2 - IoT (après config cloud)
cd iot
python mqtt_publisher.py
```

**C'est tout ! Vous pouvez développer sans Docker ! 🎉**

---

## 📝 Checklist de Configuration

- [ ] Compte MongoDB Atlas créé
- [ ] Cluster MongoDB créé et accessible
- [ ] URI MongoDB copié dans `.env`
- [ ] Compte HiveMQ (ou autre MQTT cloud) créé
- [ ] Credentials MQTT notés
- [ ] Fichier `backend/.env` configuré
- [ ] Script `mqtt_publisher.py` modifié
- [ ] Backend démarre sans erreur
- [ ] IoT publisher se connecte au broker
- [ ] Données visibles dans MongoDB Atlas
- [ ] API répond correctement

---

## 🆘 Support

Si vous rencontrez des problèmes:

1. **Erreur de connexion MongoDB**
   - Vérifiez l'IP whitelist (0.0.0.0/0)
   - Vérifiez username/password
   - Testez l'URL de connexion

2. **Erreur de connexion MQTT**
   - Vérifiez les credentials
   - Vérifiez le port (1883 ou 8883)
   - Testez avec le broker test.mosquitto.org d'abord

3. **Module Python manquant**
   ```powershell
   pip install <nom_du_module>
   ```

---

**Vous êtes maintenant prêt à développer sans Docker ! 🚀**
