# AR Clothing Try-On Web App

Fast, local AR clothing try-on prototype optimized for Apple Silicon Macs. Uses MediaPipe Pose and OpenCV for sub-2-second processing.

## Features

- Image upload or webcam capture
- Real-time pose detection
- Fast clothing overlay (1-2 seconds on M-series)
- Before/after slider comparison
- No GPU required - CPU optimized
- 100% local processing

## Tech Stack

### Backend
- Python 3.9+
- FastAPI
- MediaPipe Pose
- OpenCV
- NumPy, Pillow

### Frontend
- React 18 + TypeScript
- Vite
- TailwindCSS
- Axios

## Quick Start

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend runs at: `http://localhost:8000`

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend runs at: `http://localhost:5173`

## API Endpoints

### GET /api/garments
Get available garments catalog

**Response:**
```json
[
  {
    "id": "shirt_blue_01",
    "name": "Blue Casual Shirt",
    "image_url": "/garments/shirt_blue_01.png",
    "category": "shirt"
  }
]
```

### POST /api/detect_pose
Detect pose keypoints in image

**Request:**
```json
{
  "image_data": "data:image/jpeg;base64,..."
}
```

**Response:**
```json
{
  "keypoints": {
    "shoulders": {...},
    "hips": {...},
    "torso": {...},
    "confidence": 0.95
  },
  "success": true,
  "processing_time": 0.45
}
```

### POST /api/tryon_overlay
Apply garment overlay

**Request:**
```json
{
  "image_data": "data:image/jpeg;base64,...",
  "garment_id": "shirt_blue_01"
}
```

**Response:**
```json
{
  "result_image": "data:image/jpeg;base64,...",
  "processing_time": 1.23,
  "success": true,
  "message": "Try-on completed"
}
```

## Project Structure

```
.
├── backend/
│   ├── app/
│   │   ├── models/          # Data models
│   │   ├── routes/          # API endpoints
│   │   ├── services/        # Core logic
│   │   │   ├── pose_service.py       # MediaPipe pose detection
│   │   │   └── overlay_service.py    # OpenCV overlay engine
│   │   └── utils/           # Helper functions
│   ├── main.py              # FastAPI app
│   └── requirements.txt
│
└── frontend/
    ├── src/
    │   ├── components/      # React components
    │   ├── pages/           # Page components
    │   ├── services/        # API client
    │   └── types/           # TypeScript types
    ├── package.json
    └── vite.config.ts
```

## Adding Garments

1. Create transparent PNG (RGBA) of garment
2. Place in `backend/app/assets/garments/{garment_id}.png`
3. Add entry to catalog in `backend/app/routes/garments.py`

Example garment:
- Size: ~1000x1500px
- Format: PNG with transparency
- Background: Transparent
- Orientation: Front-facing, centered

## Performance Tips

- Images are auto-resized to max 1024px width
- MediaPipe runs in static image mode for speed
- Affine transforms used instead of complex warping
- Alpha blending optimized for CPU

## Troubleshooting

### "No pose detected"
- Ensure person is clearly visible and front-facing
- Check lighting and image quality
- Try different image

### Slow processing
- Check image resolution (auto-resizes to 1024px)
- Verify running on Apple Silicon
- Close other heavy applications

### Camera access denied
- Grant browser camera permissions
- Check System Preferences > Security & Privacy

## Development

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Build
```bash
cd frontend
npm run build
```

### Type Checking
```bash
cd frontend
npm run type-check
```

## Future Enhancements

- [ ] Drag to reposition garment
- [ ] Scale slider for garment size
- [ ] Rotation controls
- [ ] Garment color picker
- [ ] Multi-person support
- [ ] Video try-on mode

## License

MIT

## Credits

Built with:
- [MediaPipe](https://google.github.io/mediapipe/)
- [OpenCV](https://opencv.org/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [React](https://react.dev/)
