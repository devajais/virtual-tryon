# Project Structure

```
Virtual Try on/
│
├── README.md                      # Main documentation
├── QUICKSTART.md                  # Quick start guide
├── SETUP.md                       # Detailed setup instructions
├── ARCHITECTURE.md                # Architecture documentation
├── .gitignore                     # Git ignore rules
├── start.sh                       # Auto-start script
│
├── backend/                       # Python FastAPI backend
│   ├── main.py                    # FastAPI application entry
│   ├── requirements.txt           # Python dependencies
│   ├── .gitignore
│   │
│   ├── create_sample_garments.py  # Script to generate test garments
│   ├── download_test_image.py     # Script to create test person image
│   │
│   └── app/
│       ├── __init__.py
│       │
│       ├── models/                # Data models
│       │   ├── __init__.py
│       │   └── garment.py         # Pydantic models
│       │
│       ├── routes/                # API endpoints
│       │   ├── __init__.py
│       │   ├── pose.py            # POST /detect_pose
│       │   ├── tryon.py           # POST /tryon_overlay
│       │   └── garments.py        # GET /garments
│       │
│       ├── services/              # Business logic
│       │   ├── __init__.py
│       │   ├── pose_service.py    # MediaPipe pose detection
│       │   └── overlay_service.py # OpenCV overlay engine
│       │
│       ├── utils/                 # Helper functions
│       │   ├── __init__.py
│       │   └── image_utils.py     # Image encoding/decoding
│       │
│       └── assets/
│           └── garments/          # Garment PNG files
│               ├── shirt_blue_01.png
│               ├── shirt_white_01.png
│               ├── jacket_black_01.png
│               └── hoodie_gray_01.png
│
└── frontend/                      # React TypeScript frontend
    ├── package.json               # Node dependencies
    ├── tsconfig.json              # TypeScript config
    ├── tsconfig.node.json
    ├── vite.config.ts             # Vite bundler config
    ├── tailwind.config.js         # TailwindCSS config
    ├── postcss.config.js
    ├── .gitignore
    ├── index.html                 # HTML entry point
    │
    ├── public/                    # Static assets
    │
    └── src/
        ├── main.tsx               # React entry point
        ├── App.tsx                # Main app component
        ├── index.css              # Global styles (Tailwind)
        │
        ├── types/                 # TypeScript types
        │   └── index.ts           # Garment, Pose, Result types
        │
        ├── services/              # API clients
        │   └── api.ts             # Axios HTTP client
        │
        ├── pages/                 # Page components
        │   ├── Home.tsx           # Landing page
        │   └── TryOnScreen.tsx    # Main try-on interface
        │
        └── components/            # React components
            ├── ImageUploader.tsx  # File upload component
            ├── CameraCapture.tsx  # Webcam capture component
            ├── GarmentPanel.tsx   # Garment selector component
            └── ResultCanvas.tsx   # Result display with slider
```

## File Purposes

### Backend Core Files

| File | Purpose |
|------|---------|
| `main.py` | FastAPI app initialization, CORS, route registration |
| `requirements.txt` | Python package dependencies |
| `pose_service.py` | MediaPipe pose detection, keypoint extraction |
| `overlay_service.py` | OpenCV overlay engine, alpha blending |
| `image_utils.py` | Base64 encoding/decoding, image resizing |
| `pose.py` | Pose detection API endpoint |
| `tryon.py` | Try-on overlay API endpoint |
| `garments.py` | Garment catalog API endpoint |

### Frontend Core Files

| File | Purpose |
|------|---------|
| `App.tsx` | Main app with routing |
| `Home.tsx` | Landing page |
| `TryOnScreen.tsx` | Main try-on interface |
| `ImageUploader.tsx` | File upload UI |
| `CameraCapture.tsx` | Webcam capture UI |
| `GarmentPanel.tsx` | Garment selection UI |
| `ResultCanvas.tsx` | Result display with before/after slider |
| `api.ts` | HTTP client for backend API |
| `index.ts` | TypeScript type definitions |

## API Endpoints

```
Backend (http://localhost:8000)
│
├── GET  /                    # API info
├── GET  /health              # Health check
│
└── /api/
    ├── POST /detect_pose     # Detect pose keypoints
    ├── POST /tryon_overlay   # Apply garment overlay
    ├── GET  /garments        # List garments
    └── GET  /garments/{id}   # Get garment by ID
```

## Data Models

### Garment
```typescript
{
  id: string
  name: string
  image_url: string
  category: 'shirt' | 'jacket' | 'dress' | 'hoodie'
}
```

### PoseKeypoints
```typescript
{
  shoulders: { left, right, width, center_x, center_y }
  hips: { left, right, width, center_x, center_y }
  torso: { center_x, center_y, height }
  confidence: number
}
```

### TryOnResult
```typescript
{
  result_image: string (base64)
  processing_time: number
  success: boolean
  message: string
}
```

## Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **MediaPipe** - Google's pose detection library
- **OpenCV** - Image processing and computer vision
- **Pillow** - Image manipulation
- **NumPy** - Numerical computations
- **Uvicorn** - ASGI server

### Frontend
- **React 18** - UI library
- **TypeScript** - Type-safe JavaScript
- **Vite** - Fast build tool
- **TailwindCSS** - Utility-first CSS
- **Axios** - HTTP client
- **React Router** - Client-side routing

## Development Commands

### Backend
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload              # Development server
python create_sample_garments.py       # Generate test garments
python download_test_image.py          # Generate test person
```

### Frontend
```bash
cd frontend
npm run dev        # Development server
npm run build      # Production build
npm run preview    # Preview production build
```

## Port Configuration

- Backend: `8000`
- Frontend: `5173`
- API Base: `http://localhost:8000/api`

## Environment Variables

Currently using default configuration. For production:

**Backend (.env):**
```
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:5173
MAX_IMAGE_WIDTH=1024
```

**Frontend (.env):**
```
VITE_API_BASE_URL=http://localhost:8000/api
```
