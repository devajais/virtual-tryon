import { useState, useEffect } from 'react'
import apiService from '../services/api'
import type { Garment } from '../types'

interface GarmentPanelProps {
  selectedGarment: Garment | null
  onSelectGarment: (garment: Garment) => void
}

export default function GarmentPanel({ selectedGarment, onSelectGarment }: GarmentPanelProps) {
  const [garments, setGarments] = useState<Garment[]>([])
  const [loading, setLoading] = useState(true)
  const [filter, setFilter] = useState<string>('all')

  useEffect(() => {
    loadGarments()
  }, [])

  const loadGarments = async () => {
    try {
      const data = await apiService.getGarments()
      setGarments(data)
    } catch (err) {
      console.error('Failed to load garments:', err)
    } finally {
      setLoading(false)
    }
  }

  const filteredGarments = filter === 'all'
    ? garments
    : garments.filter(g => g.category === filter)

  const categories = ['all', 'shirt', 'jacket', 'hoodie', 'dress']

  return (
    <div className="space-y-4">
      {/* Category Filter */}
      <div className="flex gap-2 flex-wrap">
        {categories.map(cat => (
          <button
            key={cat}
            onClick={() => setFilter(cat)}
            className={`px-3 py-1 rounded text-sm capitalize ${
              filter === cat
                ? 'bg-primary text-white'
                : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
            }`}
          >
            {cat}
          </button>
        ))}
      </div>

      {/* Garment Grid */}
      {loading ? (
        <div className="text-center py-8 text-gray-400">Loading garments...</div>
      ) : (
        <div className="grid grid-cols-2 gap-3 max-h-96 overflow-y-auto scrollbar-hide">
          {filteredGarments.map(garment => (
            <button
              key={garment.id}
              onClick={() => onSelectGarment(garment)}
              className={`relative rounded-lg overflow-hidden border-2 transition-all ${
                selectedGarment?.id === garment.id
                  ? 'border-primary ring-2 ring-primary/50'
                  : 'border-gray-600 hover:border-gray-500'
              }`}
            >
              <div className="aspect-square bg-gray-700 flex items-center justify-center">
                {/* Placeholder for garment image */}
                <div className="text-4xl">👕</div>
              </div>
              <div className="absolute bottom-0 left-0 right-0 bg-black/70 p-2">
                <p className="text-xs text-white truncate">{garment.name}</p>
              </div>
            </button>
          ))}
        </div>
      )}
    </div>
  )
}
