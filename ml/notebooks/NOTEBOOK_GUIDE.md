# Notebook Jupyter pour l'Analyse et le Développement du Modèle ML

## 📊 Installation

Pour utiliser ce notebook:

1. Installer Jupyter:
```bash
cd ml
pip install jupyter notebook pandas matplotlib seaborn scikit-learn
```

2. Lancer Jupyter:
```bash
jupyter notebook
```

3. Ouvrir `irrigation_model_training.ipynb`

---

## 📝 Notebooks à Créer

### 1. `data_exploration.ipynb`
- Analyse exploratoire des données des capteurs
- Visualisations des distributions
- Corrélations entre features
- Détection d'anomalies

### 2. `feature_engineering.ipynb`
- Création de nouvelles features
- Normalisation et scaling
- Encodage des variables catégorielles
- Sélection de features

### 3. `model_training.ipynb`
- Préparation du dataset
- Split train/test
- Entraînement de plusieurs modèles
- Comparaison des performances
- Sauvegarde du meilleur modèle

### 4. `model_evaluation.ipynb`
- Évaluation détaillée du modèle
- Matrices de confusion
- Courbes ROC
- Feature importance
- SHAP values pour l'explicabilité

---

## 🔬 Structure des Notebooks

Chaque notebook devrait contenir:

1. **Introduction**
   - Objectif du notebook
   - Questions à répondre

2. **Import des Bibliothèques**
   ```python
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   import seaborn as sns
   from sklearn.model_selection import train_test_split
   from sklearn.preprocessing import StandardScaler
   from sklearn.ensemble import RandomForestClassifier
   ```

3. **Chargement des Données**
   ```python
   from pymongo import MongoClient
   
   client = MongoClient('mongodb://admin:smartagri123@localhost:27017/')
   db = client['agriculture']
   collection = db['sensor_readings']
   
   data = list(collection.find())
   df = pd.DataFrame(data)
   ```

4. **Analyse et Visualisation**
   - Graphiques et statistiques
   - Insights et observations

5. **Développement du Modèle**
   - Prétraitement
   - Entraînement
   - Évaluation

6. **Conclusions**
   - Résumé des résultats
   - Prochaines étapes

---

## 🎓 Exemple de Code

### Connexion à MongoDB et Chargement des Données

```python
import pandas as pd
from pymongo import MongoClient
from datetime import datetime, timedelta

# Connexion
client = MongoClient('mongodb://admin:smartagri123@localhost:27017/')
db = client['agriculture']
collection = db['sensor_readings']

# Récupérer les données
cursor = collection.find({})
data = list(cursor)

# Créer un DataFrame
df = pd.DataFrame(data)

# Extraire les features des readings
df['temperature'] = df['readings'].apply(lambda x: x['temperature']['value'])
df['humidity'] = df['readings'].apply(lambda x: x['soil_humidity']['value'])
df['ph'] = df['readings'].apply(lambda x: x['soil_ph']['value'])
df['luminosity'] = df['readings'].apply(lambda x: x['luminosity']['value'])

print(f"Dataset: {len(df)} lignes")
df.head()
```

### Visualisation

```python
import matplotlib.pyplot as plt
import seaborn as sns

# Configuration du style
sns.set_style("whitegrid")
plt.figure(figsize=(15, 10))

# Distributions des features
features = ['temperature', 'humidity', 'ph', 'luminosity']
for i, feature in enumerate(features, 1):
    plt.subplot(2, 2, i)
    sns.histplot(df[feature], kde=True)
    plt.title(f'Distribution de {feature}')
    plt.xlabel(feature)
    plt.ylabel('Fréquence')

plt.tight_layout()
plt.show()
```

### Corrélations

```python
# Matrice de corrélation
plt.figure(figsize=(10, 8))
correlation_matrix = df[features].corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0)
plt.title('Matrice de Corrélation des Features')
plt.show()
```

### Entraînement du Modèle

```python
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Créer les labels (règle simple pour commencer)
df['irrigation_needed'] = (df['humidity'] < 40).astype(int)

# Features et Target
X = df[features]
y = df['irrigation_needed']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Normalisation
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Entraînement
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)

# Prédictions
y_pred = model.predict(X_test_scaled)

# Évaluation
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2%}")
print("\nRapport de Classification:")
print(classification_report(y_test, y_pred))

# Feature Importance
feature_importance = pd.DataFrame({
    'feature': features,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(data=feature_importance, x='importance', y='feature')
plt.title('Importance des Features')
plt.show()
```

### Sauvegarde du Modèle

```python
import joblib

# Sauvegarder le modèle et le scaler
joblib.dump(model, 'models/irrigation_model_rf.pkl')
joblib.dump(scaler, 'models/scaler.pkl')

print("✓ Modèle sauvegardé dans models/")
```

---

## 🚀 Pour Aller Plus Loin

### Techniques Avancées

1. **Cross-Validation**
```python
from sklearn.model_selection import cross_val_score

scores = cross_val_score(model, X_train_scaled, y_train, cv=5)
print(f"CV Score: {scores.mean():.2%} (+/- {scores.std():.2%})")
```

2. **Grid Search pour l'Optimisation**
```python
from sklearn.model_selection import GridSearchCV

param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [5, 10, 15],
    'min_samples_split': [2, 5, 10]
}

grid_search = GridSearchCV(
    RandomForestClassifier(random_state=42),
    param_grid,
    cv=5,
    scoring='accuracy'
)

grid_search.fit(X_train_scaled, y_train)
print(f"Meilleurs paramètres: {grid_search.best_params_}")
print(f"Meilleur score: {grid_search.best_score_:.2%}")
```

3. **SHAP pour l'Explicabilité**
```python
import shap

explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X_test_scaled)

shap.summary_plot(shap_values[1], X_test, feature_names=features)
```

---

## 📁 Organisation des Notebooks

```
ml/
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_model_training.ipynb
│   └── 04_model_evaluation.ipynb
├── models/
│   ├── irrigation_model_rf.pkl
│   ├── scaler.pkl
│   └── model_v1_metadata.json
├── data/
│   ├── training_data.csv
│   └── test_data.csv
└── NOTEBOOK_GUIDE.md (ce fichier)
```

---

## 📊 Métriques à Tracker

Pour chaque expérience de modèle:

```python
experiment_log = {
    'date': '2026-01-20',
    'model_type': 'RandomForest',
    'features': features,
    'hyperparameters': {
        'n_estimators': 100,
        'max_depth': 10
    },
    'metrics': {
        'accuracy': 0.85,
        'precision': 0.82,
        'recall': 0.88,
        'f1_score': 0.85
    },
    'notes': 'Première version du modèle avec données simulées'
}
```

---

## 🎯 Objectifs des Notebooks

- ✅ Comprendre les données collectées
- ✅ Identifier les patterns et corrélations
- ✅ Créer des features pertinentes
- ✅ Entraîner et comparer plusieurs modèles
- ✅ Optimiser les hyperparamètres
- ✅ Évaluer les performances
- ✅ Sauvegarder le meilleur modèle
- ✅ Documenter le processus

---

**Bon développement ML ! 🤖🌾**
