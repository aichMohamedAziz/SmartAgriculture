"""
Service de Machine Learning pour les prédictions d'irrigation
"""

import numpy as np
from typing import Dict, Any

class IrrigationPredictor:
    """
    Modèle simple de prédiction d'irrigation
    Version 1.0: Règles basiques (à remplacer par un vrai modèle ML)
    """
    
    def __init__(self):
        self.model_version = "v1.0.0-rules"
        # Dans une version future, charger un modèle ML entraîné ici
        # self.model = joblib.load('path/to/model.pkl')
    
    def predict(self, features: Dict[str, float]) -> Dict[str, Any]:
        """
        Prédire les besoins en irrigation
        
        Args:
            features: Dictionnaire avec temperature, humidity, ph, luminosity
            
        Returns:
            Dictionnaire avec les prédictions
        """
        temperature = features.get('temperature', 25)
        humidity = features.get('humidity', 50)
        ph = features.get('ph', 6.5)
        luminosity = features.get('luminosity', 30000)
        
        # Logique de règles simples (à remplacer par un vrai modèle ML)
        irrigation_need = self._calculate_irrigation_need(
            temperature, humidity, ph, luminosity
        )
        
        # Calculer le volume d'eau recommandé
        water_volume = self._calculate_water_volume(irrigation_need, humidity)
        
        # Déterminer l'action recommandée
        action = self._determine_action(irrigation_need)
        
        # Calculer la confiance
        confidence = self._calculate_confidence(humidity, temperature)
        
        return {
            'irrigation_need_percent': round(irrigation_need, 2),
            'water_volume_liters': round(water_volume, 2),
            'action': action,
            'confidence': round(confidence, 2),
            'factors': {
                'temperature_impact': self._temperature_impact(temperature),
                'humidity_impact': self._humidity_impact(humidity),
                'ph_impact': self._ph_impact(ph),
                'luminosity_impact': self._luminosity_impact(luminosity)
            },
            'model_version': self.model_version
        }
    
    def _calculate_irrigation_need(self, temp, humidity, ph, luminosity):
        """Calculer le besoin en irrigation (0-100%)"""
        # Facteur humidité (le plus important)
        humidity_factor = max(0, 100 - humidity * 1.5)
        
        # Facteur température (plus c'est chaud, plus besoin d'eau)
        temp_factor = max(0, (temp - 20) * 2)
        
        # Facteur luminosité (forte luminosité = plus d'évaporation)
        lux_factor = (luminosity / 100000) * 20
        
        # pH a un impact moindre
        ph_factor = abs(6.5 - ph) * 5
        
        # Combinaison pondérée
        need = (humidity_factor * 0.5 + 
                temp_factor * 0.3 + 
                lux_factor * 0.15 + 
                ph_factor * 0.05)
        
        return min(100, max(0, need))
    
    def _calculate_water_volume(self, irrigation_need, current_humidity):
        """Calculer le volume d'eau recommandé en litres"""
        # Base: 10 litres pour une irrigation complète
        base_volume = 10
        
        # Ajuster selon le besoin
        volume = (irrigation_need / 100) * base_volume
        
        # Ajustement selon l'humidité actuelle
        if current_humidity < 30:
            volume *= 1.2  # Sol très sec, augmenter
        elif current_humidity > 60:
            volume *= 0.7  # Sol déjà humide, réduire
        
        return max(0, volume)
    
    def _determine_action(self, irrigation_need):
        """Déterminer l'action recommandée"""
        if irrigation_need < 30:
            return "Aucune irrigation nécessaire"
        elif irrigation_need < 60:
            return "Irrigation légère recommandée"
        else:
            return "Irrigation immédiate requise"
    
    def _calculate_confidence(self, humidity, temperature):
        """Calculer la confiance dans la prédiction"""
        # Plus les valeurs sont dans la plage normale, plus la confiance est élevée
        confidence = 70  # Base
        
        if 30 <= humidity <= 70:
            confidence += 15
        if 15 <= temperature <= 30:
            confidence += 15
        
        return min(100, confidence)
    
    def _temperature_impact(self, temp):
        """Impact de la température"""
        if temp > 30:
            return "Haute (augmente évapotranspiration)"
        elif temp < 15:
            return "Basse (réduit évapotranspiration)"
        return "Normale"
    
    def _humidity_impact(self, humidity):
        """Impact de l'humidité"""
        if humidity < 30:
            return "Critique (sol très sec)"
        elif humidity < 50:
            return "Faible (irrigation recommandée)"
        elif humidity < 70:
            return "Optimale"
        return "Élevée (risque de sur-arrosage)"
    
    def _ph_impact(self, ph):
        """Impact du pH"""
        if 6.0 <= ph <= 7.0:
            return "Optimal"
        elif 5.5 <= ph < 6.0 or 7.0 < ph <= 7.5:
            return "Acceptable"
        return "Hors de la plage optimale"
    
    def _luminosity_impact(self, lux):
        """Impact de la luminosité"""
        if lux > 50000:
            return "Haute (forte évaporation)"
        elif lux > 20000:
            return "Normale"
        return "Faible"


# Instance singleton du prédicteur
_predictor = IrrigationPredictor()


def get_irrigation_prediction(features: Dict[str, float]) -> Dict[str, Any]:
    """
    Fonction helper pour obtenir une prédiction d'irrigation
    
    Args:
        features: Dictionnaire avec les caractéristiques du capteur
        
    Returns:
        Prédiction détaillée
    """
    return _predictor.predict(features)
