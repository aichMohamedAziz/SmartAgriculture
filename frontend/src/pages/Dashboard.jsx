import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import {
  Activity,
  Radio,
  AlertTriangle,
  Thermometer,
  Droplets,
  Sun,
  RefreshCw,
} from 'lucide-react'
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from 'recharts'
import { getDashboardOverview, getDashboardRealtime, getDashboardAlerts } from '../services/api'

function Dashboard() {
  const [overview, setOverview] = useState(null)
  const [realtime, setRealtime] = useState([])
  const [alerts, setAlerts] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const fetchData = async () => {
    try {
      setLoading(true)
      const [overviewRes, realtimeRes, alertsRes] = await Promise.all([
        getDashboardOverview(),
        getDashboardRealtime(),
        getDashboardAlerts(),
      ])
      setOverview(overviewRes.data.data)
      setRealtime(realtimeRes.data.data || [])
      setAlerts(alertsRes.data.alerts || [])
      setError(null)
    } catch (err) {
      setError('Failed to load dashboard data. Make sure the backend is running.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
    const interval = setInterval(fetchData, 30000) // Refresh every 30 seconds
    return () => clearInterval(interval)
  }, [])

  if (loading && !overview) {
    return <div className="loading">Loading dashboard...</div>
  }

  if (error) {
    return (
      <div className="error-container">
        <AlertTriangle size={48} />
        <p>{error}</p>
        <button onClick={fetchData} className="btn btn-primary">
          <RefreshCw size={16} /> Retry
        </button>
      </div>
    )
  }

  return (
    <div className="dashboard">
      <header className="page-header">
        <h1>Dashboard</h1>
        <button onClick={fetchData} className="btn btn-secondary" disabled={loading}>
          <RefreshCw size={16} className={loading ? 'spinning' : ''} />
          Refresh
        </button>
      </header>

      {/* Overview Cards */}
      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon blue">
            <Radio size={24} />
          </div>
          <div className="stat-info">
            <span className="stat-value">{overview?.total_sensors || 0}</span>
            <span className="stat-label">Total Sensors</span>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon green">
            <Activity size={24} />
          </div>
          <div className="stat-info">
            <span className="stat-value">{overview?.active_sensors || 0}</span>
            <span className="stat-label">Active Sensors</span>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon orange">
            <AlertTriangle size={24} />
          </div>
          <div className="stat-info">
            <span className="stat-value">{alerts.length}</span>
            <span className="stat-label">Active Alerts</span>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon purple">
            <Activity size={24} />
          </div>
          <div className="stat-info">
            <span className="stat-value">{overview?.recent_readings || 0}</span>
            <span className="stat-label">Readings (24h)</span>
          </div>
        </div>
      </div>

      {/* Alerts Section */}
      {alerts.length > 0 && (
        <section className="alerts-section">
          <h2>Active Alerts</h2>
          <div className="alerts-list">
            {alerts.map((alert, index) => (
              <div key={index} className={`alert-item ${alert.severity}`}>
                <AlertTriangle size={20} />
                <div className="alert-content">
                  <strong>{alert.sensor_id}</strong>
                  <span>{alert.message}</span>
                </div>
                <span className={`alert-badge ${alert.severity}`}>{alert.severity}</span>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* Real-time Sensor Data */}
      <section className="realtime-section">
        <h2>Real-time Sensor Data</h2>
        {realtime.length === 0 ? (
          <div className="empty-state">
            <Radio size={48} />
            <p>No sensor data available. Start the IoT simulator to see data.</p>
          </div>
        ) : (
          <div className="sensor-cards">
            {realtime.map((sensor) => (
              <Link
                key={sensor.sensor_id}
                to={`/sensors/${sensor.sensor_id}`}
                className="sensor-card"
              >
                <div className="sensor-header">
                  <h3>{sensor.sensor_id}</h3>
                  <span className="sensor-location">{sensor.location}</span>
                </div>
                <div className="sensor-readings">
                  <div className="reading">
                    <Thermometer size={16} />
                    <span>
                      {sensor.readings?.temperature?.value?.toFixed(1) || '--'}
                      {sensor.readings?.temperature?.unit || '°C'}
                    </span>
                  </div>
                  <div className="reading">
                    <Droplets size={16} />
                    <span>
                      {sensor.readings?.soil_humidity?.value?.toFixed(1) || '--'}
                      {sensor.readings?.soil_humidity?.unit || '%'}
                    </span>
                  </div>
                  <div className="reading">
                    <Sun size={16} />
                    <span>
                      {sensor.readings?.luminosity?.value?.toLocaleString() || '--'} lux
                    </span>
                  </div>
                </div>
                <div className="sensor-footer">
                  <span className="timestamp">
                    {sensor.timestamp
                      ? new Date(sensor.timestamp).toLocaleTimeString()
                      : 'No data'}
                  </span>
                </div>
              </Link>
            ))}
          </div>
        )}
      </section>
    </div>
  )
}

export default Dashboard
