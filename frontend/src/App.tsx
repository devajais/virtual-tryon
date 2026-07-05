import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Home from './pages/Home'
import TryOnScreen from './pages/TryOnScreen'

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-900">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/tryon" element={<TryOnScreen />} />
        </Routes>
      </div>
    </Router>
  )
}

export default App
