"""
Application Flask principale pour Smart Agriculture API
"""

from flask import Flask, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

def create_app():
    """Factory pour créer l'application Flask"""
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
    app.config['MONGODB_URI'] = os.getenv('MONGODB_URI')
    app.config['MQTT_BROKER'] = os.getenv('MQTT_BROKER', 'localhost')
    app.config['MQTT_PORT'] = int(os.getenv('MQTT_PORT', 1883))
    
    # CORS
    CORS(app, resources={r"/api/*": {"origins": os.getenv('CORS_ORIGINS', '*')}})
    
    # Routes de base
    @app.route('/')
    def index():
        return jsonify({
            'message': 'Smart Agriculture API',
            'version': '1.0.0',
            'status': 'running'
        })
    
    @app.route('/health')
    def health():
        return jsonify({'status': 'healthy'}), 200
    
    # Importer et enregistrer les blueprints
    from app.api import sensors, predictions, dashboard
    app.register_blueprint(sensors.bp, url_prefix='/api/sensors')
    app.register_blueprint(predictions.bp, url_prefix='/api/predictions')
    app.register_blueprint(dashboard.bp, url_prefix='/api/dashboard')
    
    return app


def main():
    """Point d'entrée de l'application"""
    app = create_app()
    
    # Démarrer le service MQTT subscriber en arrière-plan
    from app.services.mqtt_subscriber import start_mqtt_subscriber
    start_mqtt_subscriber(app.config)
    
    # Démarrer l'application
    host = os.getenv('FLASK_HOST', '0.0.0.0')
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_ENV') == 'development'
    
    print(f"\n{'='*60}")
    print(f"🌾 Smart Agriculture API démarrée")
    print(f"{'='*60}")
    print(f"🌐 URL: http://{host}:{port}")
    print(f"📝 Environnement: {os.getenv('FLASK_ENV', 'production')}")
    print(f"{'='*60}\n")
    
    app.run(host=host, port=port, debug=debug)


if __name__ == '__main__':
    main()
