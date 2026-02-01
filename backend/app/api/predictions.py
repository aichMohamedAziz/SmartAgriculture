"""
API Routes pour les prédictions d'irrigation
"""

from flask import Blueprint, jsonify, request
from app.services.ml_service import get_irrigation_prediction

bp = Blueprint('predictions', __name__)


@bp.route('/irrigation', methods=['POST'])
def predict_irrigation():
    """
    Prédire les besoins en irrigation
    
    Body JSON:
    {
        "temperature": 25.5,
        "humidity": 45.0,
        "ph": 6.5,
        "luminosity": 50000
    }
    """
    try:
        data = request.get_json()
        
        # Validation des données
        required_fields = ['temperature', 'humidity', 'ph', 'luminosity']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'success': False,
                    'error': f'Champ manquant: {field}'
                }), 400
        
        # Faire la prédiction
        prediction = get_irrigation_prediction(data)
        
        return jsonify({
            'success': True,
            'input': data,
            'prediction': prediction
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@bp.route('/irrigation/sensor/<sensor_id>', methods=['POST'])
def predict_for_sensor(sensor_id):
    """Prédire l'irrigation basée sur les dernières données d'un capteur"""
    try:
        from app.services.database import get_collection
        
        # Obtenir la dernière lecture du capteur
        collection = get_collection('sensor_readings')
        reading = collection.find_one(
            {'sensor_id': sensor_id},
            {'_id': 0},
            sort=[('timestamp', -1)]
        )
        
        if not reading:
            return jsonify({
                'success': False,
                'error': 'Aucune donnée trouvée pour ce capteur'
            }), 404
        
        # Extraire les valeurs pour la prédiction
        input_data = {
            'temperature': reading['readings']['temperature']['value'],
            'humidity': reading['readings']['soil_humidity']['value'],
            'ph': reading['readings']['soil_ph']['value'],
            'luminosity': reading['readings']['luminosity']['value']
        }
        
        # Faire la prédiction
        prediction = get_irrigation_prediction(input_data)
        
        return jsonify({
            'success': True,
            'sensor_id': sensor_id,
            'timestamp': reading['timestamp'],
            'input': input_data,
            'prediction': prediction
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
