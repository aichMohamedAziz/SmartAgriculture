# Configuration pour le Modèle Machine Learning
# Smart Agriculture - Prédiction d'Irrigation

## 📊 Aperçu du Modèle

Ce document décrit le modèle de Machine Learning pour prédire les besoins en irrigation des cultures agricoles.

## 🎯 Objectif

Prédire si une parcelle agricole nécessite une irrigation et estimer la quantité d'eau nécessaire en fonction des paramètres environnementaux mesurés par les capteurs IoT.

## 📥 Données d'Entrée (Features)

| Feature | Type | Unité | Description | Plage typique |
|---------|------|-------|-------------|---------------|
| `temperature` | float | °C | Température de l'air ambiant | 10 - 40°C |
| `soil_humidity` | float | % | Taux d'humidité du sol | 0 - 100% |
| `soil_ph` | float | pH | Niveau de pH du sol | 4.5 - 8.5 |
| `luminosity` | int | lux | Intensité lumineuse | 0 - 100000 lux |
| `rainfall_last_24h` | float | mm | Précipitations des dernières 24h | 0 - 100 mm |
| `evapotranspiration` | float | mm/jour | Évapotranspiration estimée | 0 - 10 mm/jour |
| `crop_type` | int | - | Type de culture (encoded) | 0 - 10 |
| `soil_type` | int | - | Type de sol (encoded) | 0 - 5 |

## 📤 Données de Sortie (Target)

### Classification
- **irrigation_needed**: Booléen (Oui/Non)
  - 0: Pas d'irrigation nécessaire
  - 1: Irrigation nécessaire

### Régression
- **water_volume**: float (litres/m²)
  - Quantité d'eau recommandée pour l'irrigation

## 🔍 Types de Modèles à Explorer

### 1. **Modèles de Classification**

Pour prédire si une irrigation est nécessaire:

- **Régression Logistique**: Modèle de base, interprétable
- **Random Forest Classifier**: Robuste, gère les non-linéarités
- **XGBoost Classifier**: Performance élevée, populaire en production
- **Neural Network**: Pour les relations complexes

### 2. **Modèles de Régression**

Pour prédire la quantité d'eau:

- **Linear Regression**: Baseline simple
- **Random Forest Regressor**: Meilleure performance
- **XGBoost Regressor**: État de l'art
- **Gradient Boosting**: Alternative puissante

### 3. **Approche Multi-tâches**

Combiner classification et régression dans un seul modèle:
- Prédire d'abord si irrigation nécessaire
- Si oui, prédire la quantité

## 📊 Pipeline de Données

```
Capteurs IoT → Prétraitement → Feature Engineering → Modèle ML → Prédiction
```

### Prétraitement

1. **Normalisation**: 
   - StandardScaler pour les features numériques
   - MinMaxScaler pour certaines features (pH, humidité)

2. **Encodage**:
   - OneHotEncoder ou LabelEncoder pour les variables catégorielles
   - (crop_type, soil_type)

3. **Feature Engineering**:
   - Déficit hydrique = Évapotranspiration - Précipitations
   - Stress thermique = max(0, Température - 30)
   - Indice de sécheresse = (100 - Humidité_sol) / Évapotranspiration

## 🧠 Architecture du Modèle (Version Simple)

### Modèle Actuel (v1.0.0)

**Type**: Système basé sur des règles (rules-based)

```python
irrigation_need = (
    (100 - humidity) * 0.5 +      # Facteur humidité (50%)
    (temp - 20) * 2 * 0.3 +       # Facteur température (30%)
    (luminosity / 100000) * 20 * 0.15 +  # Facteur luminosité (15%)
    abs(6.5 - ph) * 5 * 0.05      # Facteur pH (5%)
)
```

**Limitations**:
- Pas d'apprentissage à partir des données
- Règles fixes non adaptatives
- Ne capture pas les interactions complexes
- Pas de validation statistique

### Modèle Futur (v2.0.0) - ML Avancé

**Type**: Random Forest / XGBoost

**Architecture proposée**:
```
Input Layer (8 features)
    ↓
Feature Engineering
    ↓
Random Forest / XGBoost
    ↓
Output Layer
    ├── Classification: irrigation_needed [0,1]
    └── Regression: water_volume [0-20 L/m²]
```

## 📈 Métriques d'Évaluation

### Classification
- **Accuracy**: Précision globale
- **Precision**: Éviter les fausses alarmes (irrigation non nécessaire)
- **Recall**: Ne pas manquer les irrigations nécessaires
- **F1-Score**: Équilibre precision/recall
- **AUC-ROC**: Performance globale du classificateur

### Régression
- **MAE** (Mean Absolute Error): Erreur moyenne en litres
- **RMSE** (Root Mean Squared Error): Pénalise les grandes erreurs
- **R²**: Qualité d'ajustement du modèle
- **MAPE** (Mean Absolute Percentage Error): Erreur en pourcentage

## 🎓 Entraînement du Modèle

### 1. Collecte de Données

```python
# Collecter des données historiques depuis MongoDB
from app.services.database import get_collection

collection = get_collection('sensor_readings')
data = collection.find({
    'timestamp': {'$gte': '2026-01-01'}
})
```

### 2. Préparation du Dataset

```python
import pandas as pd
from sklearn.model_selection import train_test_split

# Créer un DataFrame
df = pd.DataFrame(data)

# Features
X = df[['temperature', 'soil_humidity', 'soil_ph', 'luminosity']]

# Target (à créer manuellement ou via règles)
y = df['irrigation_needed']

# Split train/test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

### 3. Entraînement

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler

# Normalisation
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Entraînement
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    random_state=42
)
model.fit(X_train_scaled, y_train)

# Évaluation
accuracy = model.score(X_test_scaled, y_test)
print(f"Accuracy: {accuracy:.2f}")
```

### 4. Sauvegarde du Modèle

```python
import joblib

# Sauvegarder le modèle et le scaler
joblib.dump(model, 'ml/models/irrigation_model.pkl')
joblib.dump(scaler, 'ml/models/scaler.pkl')
```

## 🚀 Utilisation en Production

```python
import joblib

# Charger le modèle
model = joblib.load('ml/models/irrigation_model.pkl')
scaler = joblib.load('ml/models/scaler.pkl')

# Prédiction
new_data = [[25.5, 45.0, 6.5, 50000]]  # temp, humidity, pH, lux
new_data_scaled = scaler.transform(new_data)
prediction = model.predict(new_data_scaled)

print(f"Irrigation nécessaire: {'Oui' if prediction[0] else 'Non'}")
```

## 📊 Données d'Entraînement

### Sources de Données

1. **Données Simulées** (actuel):
   - Générées par `iot/sensors.py`
   - Idéal pour le développement et les tests

2. **Données Réelles** (futur):
   - Capteurs IoT déployés sur le terrain
   - Historique de plusieurs semaines/mois
   - Données météorologiques externes

3. **Données Publiques**:
   - Datasets agricoles (Kaggle, UCI ML Repository)
   - Données climatiques (OpenWeatherMap, NOAA)
   - Données d'irrigation (FAO, instituts agricoles)

### Taille du Dataset Recommandée

- **Minimum**: 1000 observations
- **Optimal**: 10,000+ observations
- **Production**: 50,000+ observations avec variations saisonnières

## 🔄 Pipeline d'Amélioration Continue

1. **Collecte**: Accumuler des données réelles
2. **Labeling**: Valider les prédictions avec des résultats réels
3. **Réentraînement**: Mettre à jour le modèle régulièrement
4. **A/B Testing**: Comparer les versions de modèles
5. **Monitoring**: Surveiller les performances en production

## 📝 TODO - Développement ML

- [ ] Créer un notebook Jupyter pour l'exploration de données
- [ ] Générer un dataset synthétique étiqueté
- [ ] Entraîner un modèle Random Forest
- [ ] Comparer avec XGBoost
- [ ] Implémenter la validation croisée
- [ ] Ajouter l'explicabilité (SHAP values)
- [ ] Intégrer le modèle dans l'API
- [ ] Créer un pipeline de réentraînement automatique
- [ ] Déployer sur le Cloud (Cloud ML Engine, SageMaker, etc.)

## 📚 Ressources

- [Scikit-learn Documentation](https://scikit-learn.org)
- [XGBoost Documentation](https://xgboost.readthedocs.io)
- [Agricultural Data Science](https://www.fao.org/statistics/en/)
- [IoT in Agriculture](https://www.iot-now.com/category/agriculture/)

---

**Version actuelle**: v1.0.0 (Rules-based)  
**Version cible**: v2.0.0 (ML-based)  
**Date**: Janvier 2026
