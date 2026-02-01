"""
API Routes pour les capteurs
"""

from flask import Blueprint, jsonify, request
from datetime import datetime, timedelta
from app.services.database import get_collection

bp = Blueprint('sensors', __name__)


@bp.route('/', methods=['GET'])
def get_all_sensors():
    """Obtenir la liste de tous les capteurs"""
    try:
        collection = get_collection('sensor_stats')
        sensors = list(collection.find({}, {'_id': 0}))
        
        return jsonify({
            'success': True,
            'count': len(sensors),
            'data': sensors
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@bp.route('/<sensor_id>', methods=['GET'])
def get_sensor_info(sensor_id):
    """Obtenir les informations d'un capteur spécifique"""
    try:
        collection = get_collection('sensor_stats')
        sensor = collection.find_one({'sensor_id': sensor_id}, {'_id': 0})
        
        if not sensor:
            return jsonify({
                'success': False,
                'error': 'Capteur non trouvé'
            }), 404
        
        return jsonify({
            'success': True,
            'data': sensor
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@bp.route('/<sensor_id>/readings', methods=['GET'])
def get_sensor_readings(sensor_id):
    """Obtenir les lectures d'un capteur"""
    try:
        # Paramètres de requête
        limit = int(request.args.get('limit', 100))
        hours = int(request.args.get('hours', 24))
        
        # Calculer la date de début
        start_date = datetime.now() - timedelta(hours=hours)
        
        collection = get_collection('sensor_readings')
        readings = list(collection.find(
            {
                'sensor_id': sensor_id,
                'timestamp': {'$gte': start_date.isoformat()}
            },
            {'_id': 0}
        ).sort('timestamp', -1).limit(limit))
        
        return jsonify({
            'success': True,
            'sensor_id': sensor_id,
            'count': len(readings),
            'period_hours': hours,
            'data': readings
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@bp.route('/<sensor_id>/latest', methods=['GET'])
def get_latest_reading(sensor_id):
    """Obtenir la dernière lecture d'un capteur"""
    try:
        collection = get_collection('sensor_readings')
        reading = collection.find_one(
            {'sensor_id': sensor_id},
            {'_id': 0},
            sort=[('timestamp', -1)]
        )
        
        if not reading:
            return jsonify({
                'success': False,
                'error': 'Aucune lecture trouvée'
            }), 404
        
        return jsonify({
            'success': True,
            'data': reading
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@bp.route('/<sensor_id>/stats', methods=['GET'])
def get_sensor_statistics(sensor_id):
    """Obtenir les statistiques d'un capteur"""
    try:
        hours = int(request.args.get('hours', 24))
        start_date = datetime.now() - timedelta(hours=hours)
        
        collection = get_collection('sensor_readings')
        
        # Pipeline d'agrégation MongoDB
        pipeline = [
            {
                '$match': {
                    'sensor_id': sensor_id,
                    'timestamp': {'$gte': start_date.isoformat()}
                }
            },
            {
                '$group': {
                    '_id': '$sensor_id',
                    'avg_temperature': {'$avg': '$readings.temperature.value'},
                    'avg_humidity': {'$avg': '$readings.soil_humidity.value'},
                    'avg_ph': {'$avg': '$readings.soil_ph.value'},
                    'avg_luminosity': {'$avg': '$readings.luminosity.value'},
                    'min_temperature': {'$min': '$readings.temperature.value'},
                    'max_temperature': {'$max': '$readings.temperature.value'},
                    'min_humidity': {'$min': '$readings.soil_humidity.value'},
                    'max_humidity': {'$max': '$readings.soil_humidity.value'},
                    'count': {'$sum': 1}
                }
            }
        ]
        
        result = list(collection.aggregate(pipeline))
        
        if not result:
            return jsonify({
                'success': False,
                'error': 'Pas de données pour cette période'
            }), 404
        
        stats = result[0]
        stats.pop('_id', None)
        
        return jsonify({
            'success': True,
            'sensor_id': sensor_id,
            'period_hours': hours,
            'statistics': stats
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
