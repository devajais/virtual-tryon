import { useState } from 'react'

interface ResultCanvasProps {
  originalImage: string | null
  resultImage: string | null
  isProcessing: boolean
}

export default function ResultCanvas({ originalImage, resultImage, isProcessing }: ResultCanvasProps) {
  const [showOriginal, setShowOriginal] = useState(false)
  const [sliderPosition, setSliderPosition] = useState(50)

  const displayImage = resultImage || originalImage

  const handleSliderChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setSliderPosition(Number(e.target.value))
  }

  return (
    <div className="space-y-4">
      {/* Image Display */}
      <div className="relative bg-gray-900 rounded-lg overflow-hidden" style={{ minHeight: '500px' }}>
        {isProcessing && (
          <div className="absolute inset-0 flex items-center justify-center bg-gray-900/80 z-10">
            <div className="text-center">
              <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-primary mb-4"></div>
              <p className="text-white">Processing try-on...</p>
              <p className="text-gray-400 text-sm mt-2">This should take less than 2 seconds</p>
            </div>
          </div>
        )}

        {!displayImage && !isProcessing && (
          <div className="absolute inset-0 flex items-center justify-center">
            <div className="text-center text-gray-400">
              <svg
                className="w-24 h-24 mx-auto mb-4 text-gray-600"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"
                />
              </svg>
              <p>Upload an image and select a garment to start</p>
            </div>
          </div>
        )}

        {displayImage && !isProcessing && resultImage && originalImage && (
          <div className="relative">
            {/* Before/After Slider */}
            <div className="relative w-full">
              <img
                src={originalImage}
                alt="Original"
                className="w-full"
              />
              <div
                className="absolute top-0 left-0 h-full overflow-hidden"
                style={{ width: `${sliderPosition}%` }}
              >
                <img
                  src={resultImage}
                  alt="Result"
                  className="w-full"
                  style={{ width: '100vw', maxWidth: '100%' }}
                />
              </div>

              {/* Slider Control */}
              <div
                className="absolute top-0 bottom-0 w-1 bg-white cursor-ew-resize"
                style={{ left: `${sliderPosition}%` }}
              >
                <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-8 h-8 bg-white rounded-full shadow-lg flex items-center justify-center">
                  <svg className="w-4 h-4 text-gray-900" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M8 5l-4 4 4 4M12 5l4 4-4 4" />
                  </svg>
                </div>
              </div>
            </div>

            <input
              type="range"
              min="0"
              max="100"
              value={sliderPosition}
              onChange={handleSliderChange}
              className="absolute bottom-4 left-1/2 transform -translate-x-1/2 w-64 opacity-0 cursor-ew-resize"
            />
          </div>
        )}

        {displayImage && !isProcessing && !resultImage && (
          <img
            src={displayImage}
            alt="Preview"
            className="w-full"
          />
        )}
      </div>

      {/* Controls */}
      {resultImage && originalImage && (
        <div className="flex gap-2">
          <button
            onClick={() => setShowOriginal(!showOriginal)}
            className="flex-1 py-2 px-4 bg-gray-700 hover:bg-gray-600 text-white rounded-lg transition-colors"
          >
            {showOriginal ? 'Show Result' : 'Show Original'}
          </button>

          <button
            className="px-6 py-2 bg-gray-700 hover:bg-gray-600 text-white rounded-lg transition-colors"
          >
            Download
          </button>
        </div>
      )}

      {resultImage && (
        <div className="bg-gray-700 rounded-lg p-4">
          <div className="flex items-center justify-between mb-2">
            <span className="text-sm text-gray-300">Before / After Slider</span>
            <span className="text-xs text-gray-400">{sliderPosition}%</span>
          </div>
          <input
            type="range"
            min="0"
            max="100"
            value={sliderPosition}
            onChange={handleSliderChange}
            className="w-full"
          />
        </div>
      )}
    </div>
  )
}
