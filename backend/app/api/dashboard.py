"""
API Routes pour le dashboard
"""

from flask import Blueprint, jsonify, request
from datetime import datetime, timedelta
from app.services.database import get_collection

bp = Blueprint('dashboard', __name__)


@bp.route('/overview', methods=['GET'])
def get_dashboard_overview():
    """Obtenir un aperçu global du système"""
    try:
        # Stats des capteurs
        sensor_stats = get_collection('sensor_stats')
        total_sensors = sensor_stats.count_documents({})
        
        # Lectures récentes (dernière heure)
        readings = get_collection('sensor_readings')
        one_hour_ago = datetime.now() - timedelta(hours=1)
        recent_readings = readings.count_documents({
            'timestamp': {'$gte': one_hour_ago.isoformat()}
        })
        
        # Total de lectures
        total_readings = readings.count_documents({})
        
        # Capteurs actifs (ayant envoyé des données dans la dernière heure)
        active_sensors_pipeline = [
            {
                '$match': {
                    'timestamp': {'$gte': one_hour_ago.isoformat()}
                }
            },
            {
                '$group': {
                    '_id': '$sensor_id'
                }
            },
            {
                '$count': 'active_count'
            }
        ]
        
        active_result = list(readings.aggregate(active_sensors_pipeline))
        active_sensors = active_result[0]['active_count'] if active_result else 0
        
        return jsonify({
            'success': True,
            'data': {
                'total_sensors': total_sensors,
                'active_sensors': active_sensors,
                'recent_readings': recent_readings,
                'total_readings': total_readings,
                'timestamp': datetime.now().isoformat()
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@bp.route('/realtime', methods=['GET'])
def get_realtime_data():
    """Obtenir les dernières données de tous les capteurs"""
    try:
        collection = get_collection('sensor_readings')
        
        # Pipeline pour obtenir la dernière lecture de chaque capteur
        pipeline = [
            {
                '$sort': {'timestamp': -1}
            },
            {
                '$group': {
                    '_id': '$sensor_id',
                    'latest': {'$first': '$$ROOT'}
                }
            },
            {
                '$replaceRoot': {'newRoot': '$latest'}
            },
            {
                '$project': {'_id': 0}
            }
        ]
        
        latest_readings = list(collection.aggregate(pipeline))
        
        return jsonify({
            'success': True,
            'count': len(latest_readings),
            'data': latest_readings
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@bp.route('/alerts', methods=['GET'])
def get_alerts():
    """Obtenir les alertes du système"""
    try:
        # Définir les seuils d'alerte
        TEMP_MIN = 15
        TEMP_MAX = 35
        HUMIDITY_MIN = 30
        HUMIDITY_MAX = 70
        PH_MIN = 6.0
        PH_MAX = 7.0
        
        collection = get_collection('sensor_readings')
        
        # Obtenir les dernières lectures
        pipeline = [
            {
                '$sort': {'timestamp': -1}
            },
            {
                '$group': {
                    '_id': '$sensor_id',
                    'latest': {'$first': '$$ROOT'}
                }
            }
        ]
        
        latest_readings = list(collection.aggregate(pipeline))
        
        alerts = []
        
        for reading_doc in latest_readings:
            reading = reading_doc['latest']
            sensor_id = reading['sensor_id']
            location = reading['location']
            
            temp = reading['readings']['temperature']['value']
            humidity = reading['readings']['soil_humidity']['value']
            ph = reading['readings']['soil_ph']['value']
            
            # Vérifier les seuils
            if temp < TEMP_MIN:
                alerts.append({
                    'sensor_id': sensor_id,
                    'location': location,
                    'type': 'temperature',
                    'severity': 'warning',
                    'message': f'Température trop basse: {temp}°C',
                    'timestamp': reading['timestamp']
                })
            elif temp > TEMP_MAX:
                alerts.append({
                    'sensor_id': sensor_id,
                    'location': location,
                    'type': 'temperature',
                    'severity': 'critical',
                    'message': f'Température trop élevée: {temp}°C',
                    'timestamp': reading['timestamp']
                })
            
            if humidity < HUMIDITY_MIN:
                alerts.append({
                    'sensor_id': sensor_id,
                    'location': location,
                    'type': 'humidity',
                    'severity': 'critical',
                    'message': f'Sol trop sec: {humidity}%',
                    'timestamp': reading['timestamp']
                })
            elif humidity > HUMIDITY_MAX:
                alerts.append({
                    'sensor_id': sensor_id,
                    'location': location,
                    'type': 'humidity',
                    'severity': 'warning',
                    'message': f'Sol trop humide: {humidity}%',
                    'timestamp': reading['timestamp']
                })
            
            if ph < PH_MIN or ph > PH_MAX:
                alerts.append({
                    'sensor_id': sensor_id,
                    'location': location,
                    'type': 'ph',
                    'severity': 'warning',
                    'message': f'pH hors de la plage optimale: {ph}',
                    'timestamp': reading['timestamp']
                })
        
        return jsonify({
            'success': True,
            'count': len(alerts),
            'alerts': alerts
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
