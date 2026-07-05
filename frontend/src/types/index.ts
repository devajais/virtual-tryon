export interface Garment {
  id: string
  name: string
  image_url: string
  category: 'shirt' | 'jacket' | 'dress' | 'hoodie'
}

export interface PoseKeypoints {
  shoulders: {
    left: { x: number; y: number; z: number }
    right: { x: number; y: number; z: number }
    width: number
    center_x: number
    center_y: number
  }
  hips: {
    left: { x: number; y: number; z: number }
    right: { x: number; y: number; z: number }
    width: number
    center_x: number
    center_y: number
  }
  torso: {
    center_x: number
    center_y: number
    height: number
  }
  confidence: number
}

export interface TryOnResult {
  result_image: string
  processing_time: number
  success: boolean
  message: string
}
