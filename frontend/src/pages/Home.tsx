import { useNavigate } from 'react-router-dom'

export default function Home() {
  const navigate = useNavigate()

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900">
      <div className="text-center px-4">
        <h1 className="text-6xl font-bold text-white mb-4">
          AR Clothing Try-On
        </h1>
        <p className="text-xl text-gray-300 mb-8 max-w-2xl mx-auto">
          Experience instant virtual try-on powered by AI. Fast, accurate, and optimized for Apple Silicon.
        </p>

        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <button
            onClick={() => navigate('/tryon')}
            className="px-8 py-4 bg-primary hover:bg-indigo-600 text-white font-semibold rounded-lg transition-colors text-lg"
          >
            Start Try-On
          </button>

          <button
            className="px-8 py-4 bg-gray-700 hover:bg-gray-600 text-white font-semibold rounded-lg transition-colors text-lg"
          >
            View Demo
          </button>
        </div>

        <div className="mt-16 grid grid-cols-3 gap-8 max-w-3xl mx-auto">
          <div className="text-center">
            <div className="text-4xl font-bold text-primary mb-2">{'<2s'}</div>
            <div className="text-gray-400">Processing Time</div>
          </div>
          <div className="text-center">
            <div className="text-4xl font-bold text-primary mb-2">100%</div>
            <div className="text-gray-400">Local Processing</div>
          </div>
          <div className="text-center">
            <div className="text-4xl font-bold text-primary mb-2">M1+</div>
            <div className="text-gray-400">Optimized</div>
          </div>
        </div>
      </div>
    </div>
  )
}
