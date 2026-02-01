import { useState, useEffect } from 'react'
import { Droplets, Thermometer, Sun, Beaker, AlertTriangle, CheckCircle } from 'lucide-react'
import { predictIrrigation, getSensors, predictIrrigationForSensor } from '../services/api'

function Predictions() {
  const [mode, setMode] = useState('manual') // 'manual' or 'sensor'
  const [sensors, setSensors] = useState([])
  const [selectedSensor, setSelectedSensor] = useState('')
  const [formData, setFormData] = useState({
    temperature: 25,
    humidity: 50,
    ph: 6.5,
    luminosity: 30000,
  })
  const [prediction, setPrediction] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  useEffect(() => {
    getSensors()
      .then((res) => setSensors(res.data.data || []))
      .catch(console.error)
  }, [])

  const handleInputChange = (e) => {
    const { name, value } = e.target
    setFormData((prev) => ({
      ...prev,
      [name]: parseFloat(value),
    }))
  }

  const handleManualPredict = async (e) => {
    e.preventDefault()
    try {
      setLoading(true)
      setError(null)
      const response = await predictIrrigation(formData)
      setPrediction(response.data.prediction)
    } catch (err) {
      setError('Failed to get prediction. Please check your inputs.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleSensorPredict = async () => {
    if (!selectedSensor) return
    try {
      setLoading(true)
      setError(null)
      const response = await predictIrrigationForSensor(selectedSensor)
      setPrediction(response.data.prediction)
    } catch (err) {
      setError('Failed to get prediction for this sensor.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const getNeedLevel = (percent) => {
    if (percent >= 70) return { level: 'high', color: '#ef4444', label: 'High Need' }
    if (percent >= 40) return { level: 'medium', color: '#f59e0b', label: 'Medium Need' }
    return { level: 'low', color: '#22c55e', label: 'Low Need' }
  }

  return (
    <div className="predictions-page">
      <header className="page-header">
        <h1>Irrigation Prediction</h1>
      </header>

      {/* Mode Selector */}
      <div className="mode-selector">
        <button
          className={`mode-btn ${mode === 'manual' ? 'active' : ''}`}
          onClick={() => setMode('manual')}
        >
          Manual Input
        </button>
        <button
          className={`mode-btn ${mode === 'sensor' ? 'active' : ''}`}
          onClick={() => setMode('sensor')}
        >
          From Sensor
        </button>
      </div>

      <div className="prediction-layout">
        {/* Input Section */}
        <section className="input-section">
          {mode === 'manual' ? (
            <form onSubmit={handleManualPredict} className="prediction-form">
              <h2>Enter Sensor Values</h2>

              <div className="form-group">
                <label>
                  <Thermometer size={16} />
                  Temperature (°C)
                </label>
                <input
                  type="range"
                  name="temperature"
                  min="0"
                  max="50"
                  step="0.5"
                  value={formData.temperature}
                  onChange={handleInputChange}
                />
                <span className="range-value">{formData.temperature}°C</span>
              </div>

              <div className="form-group">
                <label>
                  <Droplets size={16} />
                  Soil Humidity (%)
                </label>
                <input
                  type="range"
                  name="humidity"
                  min="0"
                  max="100"
                  step="1"
                  value={formData.humidity}
                  onChange={handleInputChange}
                />
                <span className="range-value">{formData.humidity}%</span>
              </div>

              <div className="form-group">
                <label>
                  <Beaker size={16} />
                  Soil pH
                </label>
                <input
                  type="range"
                  name="ph"
                  min="4"
                  max="9"
                  step="0.1"
                  value={formData.ph}
                  onChange={handleInputChange}
                />
                <span className="range-value">{formData.ph}</span>
              </div>

              <div className="form-group">
                <label>
                  <Sun size={16} />
                  Luminosity (lux)
                </label>
                <input
                  type="range"
                  name="luminosity"
                  min="0"
                  max="100000"
                  step="1000"
                  value={formData.luminosity}
                  onChange={handleInputChange}
                />
                <span className="range-value">{formData.luminosity.toLocaleString()} lux</span>
              </div>

              <button type="submit" className="btn btn-primary" disabled={loading}>
                {loading ? 'Calculating...' : 'Get Prediction'}
              </button>
            </form>
          ) : (
            <div className="sensor-select-section">
              <h2>Select a Sensor</h2>
              {sensors.length === 0 ? (
                <p className="no-sensors">No sensors available. Start the IoT simulator first.</p>
              ) : (
                <>
                  <select
                    value={selectedSensor}
                    onChange={(e) => setSelectedSensor(e.target.value)}
                    className="sensor-select"
                  >
                    <option value="">-- Select a sensor --</option>
                    {sensors.map((s) => (
                      <option key={s.sensor_id} value={s.sensor_id}>
                        {s.sensor_id} - {s.location}
                      </option>
                    ))}
                  </select>
                  <button
                    className="btn btn-primary"
                    onClick={handleSensorPredict}
                    disabled={!selectedSensor || loading}
                  >
                    {loading ? 'Calculating...' : 'Get Prediction'}
                  </button>
                </>
              )}
            </div>
          )}
        </section>

        {/* Results Section */}
        <section className="results-section">
          {error && (
            <div className="error-message">
              <AlertTriangle size={20} />
              {error}
            </div>
          )}

          {prediction && (
            <div className="prediction-results">
              <h2>Irrigation Recommendation</h2>

              {/* Main Result */}
              <div className="main-result">
                <div
                  className="need-circle"
                  style={{
                    '--percent': prediction.irrigation_need_percent,
                    '--color': getNeedLevel(prediction.irrigation_need_percent).color,
                  }}
                >
                  <span className="percent">{prediction.irrigation_need_percent?.toFixed(0)}%</span>
                  <span className="label">
                    {getNeedLevel(prediction.irrigation_need_percent).label}
                  </span>
                </div>
              </div>

              {/* Water Volume */}
              <div className="water-volume">
                <Droplets size={32} />
                <div>
                  <span className="volume">{prediction.water_volume_liters?.toFixed(1)} L</span>
                  <span className="label">Recommended Water Volume</span>
                </div>
              </div>

              {/* Action Message */}
              <div className="action-message">
                <CheckCircle size={20} />
                <p>{prediction.action}</p>
              </div>

              {/* Factors Breakdown */}
              {prediction.factors && (
                <div className="factors-breakdown">
                  <h3>Factor Analysis</h3>
                  <div className="factors-list">
                    {Object.entries(prediction.factors).map(([key, value]) => (
                      <div key={key} className="factor-text-item">
                        <span className="factor-label">{key.replace(/_/g, ' ')}</span>
                        <span className="factor-description">{value}</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Confidence */}
              <div className="confidence">
                <span>Model Confidence: {prediction.confidence?.toFixed(0)}%</span>
                <span className="version">v{prediction.model_version}</span>
              </div>
            </div>
          )}

          {!prediction && !error && (
            <div className="empty-results">
              <Droplets size={64} />
              <p>Enter values and click "Get Prediction" to see irrigation recommendations</p>
            </div>
          )}
        </section>
      </div>
    </div>
  )
}

export default Predictions
