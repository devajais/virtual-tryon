import { useState, useEffect } from 'react'
import ImageUploader from '../components/ImageUploader'
import CameraCapture from '../components/CameraCapture'
import GarmentPanel from '../components/GarmentPanel'
import ResultCanvas from '../components/ResultCanvas'
import apiService from '../services/api'
import type { Garment } from '../types'

export default function TryOnScreen() {
  const [uploadedImage, setUploadedImage] = useState<string | null>(null)
  const [selectedGarment, setSelectedGarment] = useState<Garment | null>(null)
  const [resultImage, setResultImage] = useState<string | null>(null)
  const [isProcessing, setIsProcessing] = useState(false)
  const [processingTime, setProcessingTime] = useState<number | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [showCamera, setShowCamera] = useState(false)

  const handleImageUpload = (imageData: string) => {
    setUploadedImage(imageData)
    setResultImage(null)
    setError(null)
    setShowCamera(false)
  }

  const handleCameraCapture = (imageData: string) => {
    setUploadedImage(imageData)
    setResultImage(null)
    setError(null)
    setShowCamera(false)
  }

  const handleGarmentSelect = (garment: Garment) => {
    setSelectedGarment(garment)
  }

  const handleTryOn = async () => {
    if (!uploadedImage || !selectedGarment) {
      setError('Please upload an image and select a garment')
      return
    }

    setIsProcessing(true)
    setError(null)

    try {
      const result = await apiService.tryOnGarment(uploadedImage, selectedGarment.id)

      if (result.success) {
        setResultImage(result.result_image)
        setProcessingTime(result.processing_time)
      } else {
        setError(result.message || 'Try-on failed')
      }
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to process try-on')
    } finally {
      setIsProcessing(false)
    }
  }

  return (
    <div className="min-h-screen bg-gray-900 text-white">
      {/* Header */}
      <header className="bg-gray-800 border-b border-gray-700 py-4 px-6">
        <div className="max-w-7xl mx-auto flex items-center justify-between">
          <h1 className="text-2xl font-bold">AR Try-On</h1>
          <a href="/" className="text-gray-400 hover:text-white transition-colors">
            ← Back
          </a>
        </div>
      </header>

      <div className="max-w-7xl mx-auto p-6">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Panel - Input */}
          <div className="lg:col-span-1 space-y-4">
            <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
              <h2 className="text-xl font-semibold mb-4">1. Upload Photo</h2>

              <div className="flex gap-2 mb-4">
                <button
                  onClick={() => setShowCamera(false)}
                  className={`flex-1 py-2 px-4 rounded ${
                    !showCamera ? 'bg-primary text-white' : 'bg-gray-700 text-gray-300'
                  }`}
                >
                  Upload
                </button>
                <button
                  onClick={() => setShowCamera(true)}
                  className={`flex-1 py-2 px-4 rounded ${
                    showCamera ? 'bg-primary text-white' : 'bg-gray-700 text-gray-300'
                  }`}
                >
                  Camera
                </button>
              </div>

              {showCamera ? (
                <CameraCapture onCapture={handleCameraCapture} />
              ) : (
                <ImageUploader onImageUpload={handleImageUpload} />
              )}

              {uploadedImage && !showCamera && (
                <div className="mt-4">
                  <img
                    src={uploadedImage}
                    alt="Uploaded"
                    className="w-full rounded-lg border border-gray-600"
                  />
                </div>
              )}
            </div>

            <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
              <h2 className="text-xl font-semibold mb-4">2. Select Garment</h2>
              <GarmentPanel
                selectedGarment={selectedGarment}
                onSelectGarment={handleGarmentSelect}
              />
            </div>

            <button
              onClick={handleTryOn}
              disabled={!uploadedImage || !selectedGarment || isProcessing}
              className="w-full py-4 bg-primary hover:bg-indigo-600 disabled:bg-gray-600 disabled:cursor-not-allowed text-white font-semibold rounded-lg transition-colors text-lg"
            >
              {isProcessing ? 'Processing...' : 'Try On'}
            </button>

            {error && (
              <div className="bg-red-900/50 border border-red-700 rounded-lg p-4 text-red-200">
                {error}
              </div>
            )}

            {processingTime && (
              <div className="bg-green-900/50 border border-green-700 rounded-lg p-4 text-green-200">
                Processed in {processingTime.toFixed(2)}s
              </div>
            )}
          </div>

          {/* Right Panel - Result */}
          <div className="lg:col-span-2">
            <div className="bg-gray-800 rounded-lg p-6 border border-gray-700 h-full">
              <h2 className="text-xl font-semibold mb-4">Result</h2>
              <ResultCanvas
                originalImage={uploadedImage}
                resultImage={resultImage}
                isProcessing={isProcessing}
              />
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
