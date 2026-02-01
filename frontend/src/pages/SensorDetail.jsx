import { useState, useEffect } from 'react'
import { useParams, Link } from 'react-router-dom'
import {
  ArrowLeft,
  Thermometer,
  Droplets,
  Sun,
  Beaker,
  Battery,
  Signal,
  RefreshCw,
  AlertTriangle,
} from 'lucide-react'
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Legend,
} from 'recharts'
import { getSensorLatest, getSensorReadings, getSensorStats, predictIrrigationForSensor } from '../services/api'

function SensorDetail() {
  const { sensorId } = useParams()
  const [latest, setLatest] = useState(null)
  const [readings, setReadings] = useState([])
  const [stats, setStats] = useState(null)
  const [prediction, setPrediction] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const fetchData = async () => {
    try {
      setLoading(true)
      const [latestRes, readingsRes, statsRes] = await Promise.all([
        getSensorLatest(sensorId),
        getSensorReadings(sensorId, { limit: 50 }),
        getSensorStats(sensorId, { hours: 24 }),
      ])
      setLatest(latestRes.data.data)
      setReadings(readingsRes.data.data || [])
      setStats(statsRes.data.statistics)
      setError(null)

      // Get irrigation prediction
      try {
        const predRes = await predictIrrigationForSensor(sensorId)
        setPrediction(predRes.data.prediction)
      } catch {
        // Prediction might fail if no data, that's ok
      }
    } catch (err) {
      setError('Failed to load sensor data.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
    const interval = setInterval(fetchData, 30000)
    return () => clearInterval(interval)
  }, [sensorId])

  // Transform readings for chart
  const chartData = readings
    .slice()
    .reverse()
    .map((r) => ({
      time: new Date(r.timestamp).toLocaleTimeString(),
      temperature: r.readings?.temperature?.value,
      humidity: r.readings?.soil_humidity?.value,
      ph: r.readings?.soil_ph?.value,
    }))

  if (loading && !latest) {
    return <div className="loading">Loading sensor data...</div>
  }

  if (error) {
    return (
      <div className="error-container">
        <AlertTriangle size={48} />
        <p>{error}</p>
        <Link to="/sensors" className="btn btn-secondary">
          <ArrowLeft size={16} /> Back to Sensors
        </Link>
      </div>
    )
  }

  const r = latest?.readings || {}

  return (
    <div className="sensor-detail">
      <header className="page-header">
        <div className="header-left">
          <Link to="/sensors" className="back-link">
            <ArrowLeft size={20} />
          </Link>
          <div>
            <h1>{sensorId}</h1>
            <span className="location">{latest?.location || 'Unknown location'}</span>
          </div>
        </div>
        <button onClick={fetchData} className="btn btn-secondary" disabled={loading}>
          <RefreshCw size={16} className={loading ? 'spinning' : ''} />
          Refresh
        </button>
      </header>

      {/* Current Readings */}
      <section className="current-readings">
        <h2>Current Readings</h2>
        <div className="readings-grid">
          <div className="reading-card">
            <div className="reading-icon temperature">
              <Thermometer size={24} />
            </div>
            <div className="reading-info">
              <span className="reading-value">
                {r.temperature?.value?.toFixed(1) || '--'}
                <small>{r.temperature?.unit || '°C'}</small>
              </span>
              <span className="reading-label">Temperature</span>
            </div>
          </div>
          <div className="reading-card">
            <div className="reading-icon humidity">
              <Droplets size={24} />
            </div>
            <div className="reading-info">
              <span className="reading-value">
                {r.soil_humidity?.value?.toFixed(1) || '--'}
                <small>{r.soil_humidity?.unit || '%'}</small>
              </span>
              <span className="reading-label">Soil Humidity</span>
              {r.soil_humidity?.level && (
                <span className={`level-badge ${r.soil_humidity.level.toLowerCase()}`}>
                  {r.soil_humidity.level}
                </span>
              )}
            </div>
          </div>
          <div className="reading-card">
            <div className="reading-icon ph">
              <Beaker size={24} />
            </div>
            <div className="reading-info">
              <span className="reading-value">
                {r.soil_ph?.value?.toFixed(1) || '--'}
                <small>{r.soil_ph?.unit || 'pH'}</small>
              </span>
              <span className="reading-label">Soil pH</span>
            </div>
          </div>
          <div className="reading-card">
            <div className="reading-icon luminosity">
              <Sun size={24} />
            </div>
            <div className="reading-info">
              <span className="reading-value">
                {r.luminosity?.value?.toLocaleString() || '--'}
                <small>{r.luminosity?.unit || 'lux'}</small>
              </span>
              <span className="reading-label">Luminosity</span>
            </div>
          </div>
        </div>
      </section>

      {/* Metadata */}
      {latest?.metadata && (
        <section className="metadata-section">
          <div className="metadata-items">
            <div className="metadata-item">
              <Battery size={16} />
              <span>Battery: {latest.metadata.battery_level}%</span>
            </div>
            <div className="metadata-item">
              <Signal size={16} />
              <span>Signal: {latest.metadata.signal_strength}%</span>
            </div>
            <div className="metadata-item">
              <span>Last update: {new Date(latest.timestamp).toLocaleString()}</span>
            </div>
          </div>
        </section>
      )}

      {/* Irrigation Prediction */}
      {prediction && (
        <section className="prediction-section">
          <h2>Irrigation Recommendation</h2>
          <div className="prediction-card">
            <div className="prediction-main">
              <div className="prediction-value">
                <span className="big-number">{prediction.irrigation_need_percent?.toFixed(0)}%</span>
                <span className="label">Irrigation Need</span>
              </div>
              <div className="prediction-action">
                <Droplets size={32} />
                <span>{prediction.water_volume_liters?.toFixed(1)} L</span>
              </div>
            </div>
            <p className="prediction-message">{prediction.action}</p>
            <div className="prediction-confidence">
              Confidence: {prediction.confidence?.toFixed(0)}%
            </div>
          </div>
        </section>
      )}

      {/* Statistics */}
      {stats && (
        <section className="stats-section">
          <h2>24-Hour Statistics</h2>
          <div className="stats-table">
            <table>
              <thead>
                <tr>
                  <th>Metric</th>
                  <th>Min</th>
                  <th>Avg</th>
                  <th>Max</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>Temperature</td>
                  <td>{stats.min_temperature?.toFixed(1) || '--'}°C</td>
                  <td>{stats.avg_temperature?.toFixed(1) || '--'}°C</td>
                  <td>{stats.max_temperature?.toFixed(1) || '--'}°C</td>
                </tr>
                <tr>
                  <td>Humidity</td>
                  <td>{stats.min_humidity?.toFixed(1) || '--'}%</td>
                  <td>{stats.avg_humidity?.toFixed(1) || '--'}%</td>
                  <td>{stats.max_humidity?.toFixed(1) || '--'}%</td>
                </tr>
                <tr>
                  <td>pH</td>
                  <td>{stats.min_ph?.toFixed(2) || '--'}</td>
                  <td>{stats.avg_ph?.toFixed(2) || '--'}</td>
                  <td>{stats.max_ph?.toFixed(2) || '--'}</td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>
      )}

      {/* Chart */}
      {chartData.length > 0 && (
        <section className="chart-section">
          <h2>Recent Trends</h2>
          <div className="chart-container">
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="time" />
                <YAxis yAxisId="left" />
                <YAxis yAxisId="right" orientation="right" />
                <Tooltip />
                <Legend />
                <Line
                  yAxisId="left"
                  type="monotone"
                  dataKey="temperature"
                  stroke="#ef4444"
                  name="Temperature (°C)"
                  dot={false}
                />
                <Line
                  yAxisId="right"
                  type="monotone"
                  dataKey="humidity"
                  stroke="#3b82f6"
                  name="Humidity (%)"
                  dot={false}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </section>
      )}
    </div>
  )
}

export default SensorDetail
