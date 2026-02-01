"""
Client MQTT pour publier les données des capteurs IoT
Envoie les données des capteurs vers le broker MQTT
"""

import json
import time
import paho.mqtt.client as mqtt
from datetime import datetime
from sensors import SensorSimulator

class MQTTPublisher:
    """Classe pour publier les données des capteurs via MQTT"""
    
    def __init__(self, broker_address="localhost", broker_port=1883):
        self.broker_address = broker_address
        self.broker_port = broker_port
        self.client = mqtt.Client(client_id="iot_sensor_publisher")
        self.connected = False
        self.simulator = SensorSimulator()
        
        # Configuration des callbacks
        self.client.on_connect = self.on_connect
        self.client.on_disconnect = self.on_disconnect
        self.client.on_publish = self.on_publish
    
    def on_connect(self, client, userdata, flags, rc):
        """Callback appelé lors de la connexion au broker"""
        if rc == 0:
            self.connected = True
            print(f"✓ Connecté au broker MQTT: {self.broker_address}:{self.broker_port}")
        else:
            print(f"✗ Échec de connexion au broker MQTT. Code: {rc}")
            self.connected = False
    
    def on_disconnect(self, client, userdata, rc):
        """Callback appelé lors de la déconnexion du broker"""
        self.connected = False
        if rc != 0:
            print(f"⚠️  Déconnexion inattendue du broker. Code: {rc}")
        else:
            print("✓ Déconnecté du broker MQTT")
    
    def on_publish(self, client, userdata, mid):
        """Callback appelé après publication d'un message"""
        pass  # Message publié avec succès
    
    def connect(self):
        """Connexion au broker MQTT"""
        try:
            print(f"🔌 Connexion au broker MQTT {self.broker_address}:{self.broker_port}...")
            self.client.connect(self.broker_address, self.broker_port, keepalive=60)
            self.client.loop_start()
            
            # Attendre la connexion
            timeout = 10
            start_time = time.time()
            while not self.connected and (time.time() - start_time) < timeout:
                time.sleep(0.1)
            
            if not self.connected:
                raise Exception("Timeout lors de la connexion au broker")
                
            return True
        except Exception as e:
            print(f"✗ Erreur de connexion au broker: {e}")
            return False
    
    def disconnect(self):
        """Déconnexion du broker MQTT"""
        self.client.loop_stop()
        self.client.disconnect()
    
    def publish_sensor_data(self, sensor_data):
        """Publie les données d'un capteur sur MQTT"""
        if not self.connected:
            print("⚠️  Non connecté au broker MQTT")
            return False
        
        try:
            sensor_id = sensor_data['sensor_id']
            topic = f"agriculture/sensors/{sensor_id}/data"
            
            # Convertir en JSON
            payload = json.dumps(sensor_data, ensure_ascii=False)
            
            # Publier le message avec QoS 1
            result = self.client.publish(topic, payload, qos=1)
            
            if result.rc == mqtt.MQTT_ERR_SUCCESS:
                print(f"📤 Publié: {sensor_id} -> {topic}")
                return True
            else:
                print(f"✗ Échec de publication pour {sensor_id}")
                return False
                
        except Exception as e:
            print(f"✗ Erreur lors de la publication: {e}")
            return False
    
    def publish_all_sensors(self):
        """Collecte et publie les données de tous les capteurs"""
        all_data = self.simulator.collect_all_data()
        
        success_count = 0
        for sensor_data in all_data:
            if self.publish_sensor_data(sensor_data):
                success_count += 1
        
        print(f"✓ {success_count}/{len(all_data)} capteurs publiés avec succès")
        return success_count
    
    def run(self, interval=10):
        """Boucle principale pour publier périodiquement les données"""
        print("\n" + "="*60)
        print("🌾 Démarrage du publisher MQTT des capteurs agricoles")
        print("="*60)
        
        if not self.connect():
            print("✗ Impossible de se connecter au broker MQTT")
            return
        
        try:
            iteration = 0
            while True:
                iteration += 1
                print(f"\n📊 Itération #{iteration} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                print("-"*60)
                
                # Publier les données de tous les capteurs
                self.publish_all_sensors()
                
                print(f"\n⏳ Attente de {interval} secondes avant la prochaine publication...")
                time.sleep(interval)
                
        except KeyboardInterrupt:
            print("\n\n🛑 Arrêt du publisher par l'utilisateur")
        finally:
            self.disconnect()
            print("Au revoir ! 👋")


def main():
    """Fonction principale"""
    import os

    # Configuration du broker MQTT via variables d'environnement
    BROKER_ADDRESS = os.getenv("MQTT_BROKER", "localhost")
    BROKER_PORT = int(os.getenv("MQTT_PORT", 1883))
    PUBLISH_INTERVAL = int(os.getenv("PUBLISH_INTERVAL", 10))

    publisher = MQTTPublisher(BROKER_ADDRESS, BROKER_PORT)
    publisher.run(PUBLISH_INTERVAL)


if __name__ == "__main__":
    main()
