import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || '/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Dashboard endpoints
export const getDashboardOverview = () => api.get('/dashboard/overview')
export const getDashboardRealtime = () => api.get('/dashboard/realtime')
export const getDashboardAlerts = () => api.get('/dashboard/alerts')

// Sensors endpoints
export const getSensors = () => api.get('/sensors/')
export const getSensor = (sensorId) => api.get(`/sensors/${sensorId}`)
export const getSensorReadings = (sensorId, params = {}) =>
  api.get(`/sensors/${sensorId}/readings`, { params })
export const getSensorLatest = (sensorId) => api.get(`/sensors/${sensorId}/latest`)
export const getSensorStats = (sensorId, params = {}) =>
  api.get(`/sensors/${sensorId}/stats`, { params })

// Predictions endpoints
export const predictIrrigation = (data) => api.post('/predictions/irrigation', data)
export const predictIrrigationForSensor = (sensorId) =>
  api.post(`/predictions/irrigation/sensor/${sensorId}`)

export default api
