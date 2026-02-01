import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import {
  Radio,
  MapPin,
  Activity,
  Battery,
  Signal,
  RefreshCw,
  AlertTriangle,
} from 'lucide-react'
import { getSensors } from '../services/api'

function Sensors() {
  const [sensors, setSensors] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const fetchSensors = async () => {
    try {
      setLoading(true)
      const response = await getSensors()
      setSensors(response.data.data || [])
      setError(null)
    } catch (err) {
      setError('Failed to load sensors. Make sure the backend is running.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchSensors()
  }, [])

  if (loading && sensors.length === 0) {
    return <div className="loading">Loading sensors...</div>
  }

  if (error) {
    return (
      <div className="error-container">
        <AlertTriangle size={48} />
        <p>{error}</p>
        <button onClick={fetchSensors} className="btn btn-primary">
          <RefreshCw size={16} /> Retry
        </button>
      </div>
    )
  }

  return (
    <div className="sensors-page">
      <header className="page-header">
        <h1>Sensors</h1>
        <button onClick={fetchSensors} className="btn btn-secondary" disabled={loading}>
          <RefreshCw size={16} className={loading ? 'spinning' : ''} />
          Refresh
        </button>
      </header>

      {sensors.length === 0 ? (
        <div className="empty-state">
          <Radio size={64} />
          <h2>No Sensors Found</h2>
          <p>Start the IoT simulator to register sensors and see data.</p>
        </div>
      ) : (
        <div className="sensors-grid">
          {sensors.map((sensor) => (
            <Link
              key={sensor.sensor_id}
              to={`/sensors/${sensor.sensor_id}`}
              className="sensor-list-card"
            >
              <div className="sensor-list-header">
                <Radio size={24} className="sensor-icon" />
                <div>
                  <h3>{sensor.sensor_id}</h3>
                  <span className="location">
                    <MapPin size={14} />
                    {sensor.location || 'Unknown location'}
                  </span>
                </div>
              </div>

              <div className="sensor-stats">
                <div className="stat">
                  <Activity size={16} />
                  <span>{sensor.total_readings || 0} readings</span>
                </div>
                {sensor.last_reading && (
                  <div className="stat">
                    <span className="last-seen">
                      Last: {new Date(sensor.last_reading).toLocaleString()}
                    </span>
                  </div>
                )}
              </div>

              <div className="sensor-status">
                <span className={`status-badge ${sensor.total_readings > 0 ? 'active' : 'inactive'}`}>
                  {sensor.total_readings > 0 ? 'Active' : 'No Data'}
                </span>
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  )
}

export default Sensors
