import axios from 'axios'
import type { Garment, PoseKeypoints, TryOnResult } from '../types'

const API_BASE_URL = 'http://localhost:8000/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const apiService = {
  /**
   * Get available garments
   */
  async getGarments(category?: string): Promise<Garment[]> {
    const params = category ? { category } : {}
    const response = await api.get('/garments', { params })
    return response.data
  },

  /**
   * Detect pose in image
   */
  async detectPose(imageData: string): Promise<{ keypoints: PoseKeypoints; success: boolean; message: string }> {
    const response = await api.post('/detect_pose', {
      image_data: imageData,
    })
    return response.data
  },

  /**
   * Apply garment try-on
   */
  async tryOnGarment(imageData: string, garmentId: string): Promise<TryOnResult> {
    const response = await api.post('/tryon_overlay', {
      image_data: imageData,
      garment_id: garmentId,
    })
    return response.data
  },
}

export default apiService
