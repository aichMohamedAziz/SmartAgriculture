"""
Service MQTT Subscriber
Reçoit les données des capteurs IoT et les stocke dans MongoDB
"""

import json
import os
import uuid
import paho.mqtt.client as mqtt
from datetime import datetime
from threading import Thread
from app.services.database import get_collection

class MQTTSubscriber:
    """Subscriber MQTT pour recevoir les données des capteurs"""

    def __init__(self, broker_address, broker_port):
        self.broker_address = broker_address
        self.broker_port = broker_port
        # Use unique client ID to avoid conflicts with Flask reloader
        client_id = f"backend_subscriber_{uuid.uuid4().hex[:8]}"
        self.client = mqtt.Client(client_id=client_id)
        self.connected = False
        
        # Configuration des callbacks
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.on_disconnect = self.on_disconnect
    
    def on_connect(self, client, userdata, flags, rc):
        """Callback lors de la connexion au broker"""
        if rc == 0:
            self.connected = True
            print(f"✓ MQTT Subscriber connecté au broker")
            # S'abonner aux topics des capteurs
            client.subscribe("agriculture/sensors/+/data")
            print(f"✓ Abonné au topic: agriculture/sensors/+/data")
        else:
            print(f"✗ Échec de connexion MQTT. Code: {rc}")
    
    def on_disconnect(self, client, userdata, rc):
        """Callback lors de la déconnexion"""
        self.connected = False
        if rc != 0:
            print(f"⚠️  Déconnexion MQTT inattendue. Code: {rc}")
    
    def on_message(self, client, userdata, msg):
        """Callback lors de la réception d'un message"""
        try:
            # Décoder le payload JSON
            payload = json.loads(msg.payload.decode())
            
            # Ajouter des métadonnées
            payload['received_at'] = datetime.now().isoformat()
            payload['mqtt_topic'] = msg.topic
            
            # Stocker dans MongoDB
            self.store_sensor_data(payload)
            
            sensor_id = payload.get('sensor_id', 'unknown')
            print(f"📥 Message reçu: {sensor_id}")
            
        except json.JSONDecodeError as e:
            print(f"✗ Erreur de décodage JSON: {e}")
        except Exception as e:
            print(f"✗ Erreur lors du traitement du message: {e}")
    
    def store_sensor_data(self, data):
        """Stocker les données du capteur dans MongoDB"""
        try:
            collection = get_collection('sensor_readings')
            result = collection.insert_one(data)
            
            # Mettre à jour les statistiques du capteur
            self.update_sensor_stats(data)
            
            return str(result.inserted_id)
        except Exception as e:
            print(f"✗ Erreur lors du stockage dans MongoDB: {e}")
            return None
    
    def update_sensor_stats(self, data):
        """Mettre à jour les statistiques du capteur"""
        try:
            collection = get_collection('sensor_stats')
            sensor_id = data['sensor_id']
            
            collection.update_one(
                {'sensor_id': sensor_id},
                {
                    '$set': {
                        'last_reading': data['timestamp'],
                        'location': data['location']
                    },
                    '$inc': {'total_readings': 1}
                },
                upsert=True
            )
        except Exception as e:
            print(f"✗ Erreur lors de la mise à jour des stats: {e}")
    
    def connect(self):
        """Se connecter au broker MQTT"""
        try:
            print(f"🔌 Connexion au broker MQTT {self.broker_address}:{self.broker_port}...")
            self.client.connect(self.broker_address, self.broker_port, keepalive=60)
            return True
        except Exception as e:
            print(f"✗ Erreur de connexion au broker MQTT: {e}")
            return False
    
    def start(self):
        """Démarrer la boucle du subscriber"""
        if self.connect():
            self.client.loop_start()
            print("✓ MQTT Subscriber démarré")
            return True
        return False
    
    def stop(self):
        """Arrêter le subscriber"""
        self.client.loop_stop()
        self.client.disconnect()
        print("✓ MQTT Subscriber arrêté")


# Instance globale
_mqtt_subscriber = None


def start_mqtt_subscriber(config):
    """Démarrer le subscriber MQTT en arrière-plan"""
    global _mqtt_subscriber

    # Skip in Flask reloader parent process (only run in child)
    if os.environ.get('WERKZEUG_RUN_MAIN') != 'true' and os.environ.get('FLASK_ENV') == 'development':
        print("⏭️  MQTT Subscriber: attente du processus principal Flask...")
        return

    # Prevent multiple starts
    if _mqtt_subscriber is not None:
        print("⚠️  MQTT Subscriber déjà démarré")
        return

    broker = config.get('MQTT_BROKER', 'localhost')
    port = config.get('MQTT_PORT', 1883)

    _mqtt_subscriber = MQTTSubscriber(broker, port)

    # Démarrer dans un thread séparé
    thread = Thread(target=_mqtt_subscriber.start, daemon=True)
    thread.start()


def get_subscriber():
    """Obtenir l'instance du subscriber"""
    return _mqtt_subscriber
