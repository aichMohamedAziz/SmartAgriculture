"""
Simulateur de capteurs IoT pour Smart Agriculture
Simule les données de capteurs agricoles (température, humidité, pH, luminosité)
"""

import random
import time
import json
from datetime import datetime
from typing import Dict, Any

class AgricultureSensor:
    """Classe pour simuler un capteur agricole"""
    
    def __init__(self, sensor_id: str, location: str):
        self.sensor_id = sensor_id
        self.location = location
        self.last_reading_time = None
        
    def generate_temperature(self) -> float:
        """Génère une température entre 15°C et 35°C"""
        base_temp = 25.0
        variation = random.gauss(0, 5)  # Variation normale
        # Variation circadienne (jour/nuit)
        hour = datetime.now().hour
        circadian = 5 * (1 if 10 <= hour <= 18 else -1)
        return round(base_temp + variation + circadian, 2)
    
    def generate_humidity(self) -> float:
        """Génère un taux d'humidité du sol entre 20% et 80%"""
        base_humidity = 50.0
        variation = random.gauss(0, 10)
        humidity = base_humidity + variation
        return round(max(20, min(80, humidity)), 2)
    
    def generate_ph(self) -> float:
        """Génère un pH du sol entre 5.5 et 7.5"""
        base_ph = 6.5
        variation = random.gauss(0, 0.3)
        ph = base_ph + variation
        return round(max(5.5, min(7.5, ph)), 2)
    
    def generate_luminosity(self) -> int:
        """Génère une luminosité entre 0 et 100000 lux"""
        hour = datetime.now().hour
        # Simulation du cycle jour/nuit
        if 6 <= hour <= 18:
            # Jour: haute luminosité
            base_lux = 50000
            variation = random.randint(-10000, 20000)
        else:
            # Nuit: faible luminosité
            base_lux = 100
            variation = random.randint(-50, 50)
        return max(0, base_lux + variation)
    
    def generate_soil_moisture_level(self) -> str:
        """Détermine le niveau d'humidité du sol"""
        humidity = self.generate_humidity()
        if humidity < 30:
            return "Sec"
        elif humidity < 60:
            return "Optimal"
        else:
            return "Humide"
    
    def read_sensor_data(self) -> Dict[str, Any]:
        """Lit et retourne toutes les données du capteur"""
        timestamp = datetime.now().isoformat()
        
        temperature = self.generate_temperature()
        humidity = self.generate_humidity()
        ph = self.generate_ph()
        luminosity = self.generate_luminosity()
        
        data = {
            "sensor_id": self.sensor_id,
            "location": self.location,
            "timestamp": timestamp,
            "readings": {
                "temperature": {
                    "value": temperature,
                    "unit": "°C"
                },
                "soil_humidity": {
                    "value": humidity,
                    "unit": "%",
                    "level": self.generate_soil_moisture_level()
                },
                "soil_ph": {
                    "value": ph,
                    "unit": "pH"
                },
                "luminosity": {
                    "value": luminosity,
                    "unit": "lux"
                }
            },
            "metadata": {
                "battery_level": random.randint(60, 100),
                "signal_strength": random.randint(70, 100)
            }
        }
        
        self.last_reading_time = timestamp
        return data


class SensorSimulator:
    """Gestionnaire de plusieurs capteurs"""
    
    def __init__(self):
        self.sensors = []
        self.initialize_sensors()
    
    def initialize_sensors(self):
        """Initialise plusieurs capteurs à différents emplacements"""
        locations = [
            ("sensor_001", "Parcelle A - Tomates"),
            ("sensor_002", "Parcelle B - Carottes"),
            ("sensor_003", "Parcelle C - Laitue"),
            ("sensor_004", "Parcelle D - Concombres"),
            ("sensor_005", "Serre 1 - Fraises")
        ]
        
        for sensor_id, location in locations:
            sensor = AgricultureSensor(sensor_id, location)
            self.sensors.append(sensor)
        
        print(f"✓ {len(self.sensors)} capteurs initialisés")
    
    def collect_all_data(self) -> list:
        """Collecte les données de tous les capteurs"""
        all_data = []
        for sensor in self.sensors:
            data = sensor.read_sensor_data()
            all_data.append(data)
        return all_data
    
    def display_data(self, data: Dict[str, Any]):
        """Affiche les données d'un capteur de manière lisible"""
        print(f"\n{'='*60}")
        print(f"Capteur: {data['sensor_id']} - {data['location']}")
        print(f"Timestamp: {data['timestamp']}")
        print(f"{'='*60}")
        print(f"🌡️  Température: {data['readings']['temperature']['value']}°C")
        print(f"💧 Humidité sol: {data['readings']['soil_humidity']['value']}% ({data['readings']['soil_humidity']['level']})")
        print(f"⚗️  pH du sol: {data['readings']['soil_ph']['value']}")
        print(f"☀️  Luminosité: {data['readings']['luminosity']['value']} lux")
        print(f"🔋 Batterie: {data['metadata']['battery_level']}%")
        print(f"📶 Signal: {data['metadata']['signal_strength']}%")


def main():
    """Fonction principale pour tester le simulateur"""
    print("🌾 Démarrage du simulateur de capteurs agricoles IoT")
    print("="*60)
    
    simulator = SensorSimulator()
    
    try:
        iteration = 0
        while True:
            iteration += 1
            print(f"\n📊 Itération #{iteration} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            # Collecter les données de tous les capteurs
            all_data = simulator.collect_all_data()
            
            # Afficher les données de chaque capteur
            for data in all_data:
                simulator.display_data(data)
            
            # Sauvegarder dans un fichier JSON (optionnel)
            with open('sensor_data.json', 'w', encoding='utf-8') as f:
                json.dump(all_data, f, indent=2, ensure_ascii=False)
            
            print(f"\n✓ Données sauvegardées dans sensor_data.json")
            print(f"⏳ Attente de 10 secondes avant la prochaine lecture...")
            
            time.sleep(10)  # Lecture toutes les 10 secondes
            
    except KeyboardInterrupt:
        print("\n\n🛑 Arrêt du simulateur par l'utilisateur")
        print("Au revoir ! 👋")


if __name__ == "__main__":
    main()
