import { Routes, Route, NavLink } from 'react-router-dom'
import { Leaf, LayoutDashboard, Radio, Droplets } from 'lucide-react'
import Dashboard from './pages/Dashboard'
import Sensors from './pages/Sensors'
import SensorDetail from './pages/SensorDetail'
import Predictions from './pages/Predictions'

function App() {
  return (
    <div className="app">
      <nav className="sidebar">
        <div className="logo">
          <Leaf size={32} />
          <span>Smart Agriculture</span>
        </div>
        <ul className="nav-links">
          <li>
            <NavLink to="/" end>
              <LayoutDashboard size={20} />
              <span>Dashboard</span>
            </NavLink>
          </li>
          <li>
            <NavLink to="/sensors">
              <Radio size={20} />
              <span>Sensors</span>
            </NavLink>
          </li>
          <li>
            <NavLink to="/predictions">
              <Droplets size={20} />
              <span>Irrigation</span>
            </NavLink>
          </li>
        </ul>
      </nav>
      <main className="main-content">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/sensors" element={<Sensors />} />
          <Route path="/sensors/:sensorId" element={<SensorDetail />} />
          <Route path="/predictions" element={<Predictions />} />
        </Routes>
      </main>
    </div>
  )
}

export default App
