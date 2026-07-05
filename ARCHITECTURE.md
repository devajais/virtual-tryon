# Architecture Documentation

## System Overview

The AR Clothing Try-On app uses a client-server architecture with a React frontend and FastAPI backend. The core overlay engine uses MediaPipe for pose detection and OpenCV for image processing.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend (React)                      │
│  ┌─────────────┐  ┌──────────────┐  ┌──────────────┐       │
│  │   Home      │  │  TryOnScreen │  │  Components  │       │
│  └─────────────┘  └──────────────┘  └──────────────┘       │
│         │                  │                  │              │
│         └──────────────────┴──────────────────┘              │
│                           │                                  │
│                    ┌──────▼──────┐                          │
│                    │  API Service │                          │
│                    └──────┬──────┘                          │
└───────────────────────────┼─────────────────────────────────┘
                            │ HTTP/JSON
┌───────────────────────────▼─────────────────────────────────┐
│                     Backend (FastAPI)                        │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                    API Routes                         │  │
│  │  /detect_pose  │  /tryon_overlay  │  /garments       │  │
│  └────────┬───────────────┬────────────────┬─────────────┘  │
│           │               │                │                 │
│  ┌────────▼──────┐  ┌────▼─────────┐  ┌──▼──────────┐     │
│  │ PoseService   │  │ OverlayServ. │  │  Garment     │     │
│  │               │  │              │  │  Catalog     │     │
│  │ MediaPipe     │  │  OpenCV      │  │              │     │
│  │ Pose          │  │  Transforms  │  │              │     │
│  └───────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

## Component Breakdown

### Frontend Components

#### Pages
- **Home**: Landing page with app intro
- **TryOnScreen**: Main application interface

#### Components
- **ImageUploader**: File upload with drag-drop
- **CameraCapture**: Webcam capture with preview
- **GarmentPanel**: Garment catalog browser with filters
- **ResultCanvas**: Result display with before/after slider

#### Services
- **apiService**: Axios-based HTTP client for backend API

### Backend Components

#### Services

**PoseService** (`app/services/pose_service.py`)
- Wraps MediaPipe Pose detection
- Extracts key landmarks (shoulders, hips, torso)
- Returns normalized coordinates
- Calculates torso bounding box

**OverlayService** (`app/services/overlay_service.py`)
- Loads garment images with transparency
- Calculates garment scaling based on body measurements
- Applies affine transformations (rotation, scale)
- Alpha blends garment onto person image

#### Routes

**Pose Routes** (`app/routes/pose.py`)
- `POST /detect_pose`: Detect pose keypoints

**Try-On Routes** (`app/routes/tryon.py`)
- `POST /tryon_overlay`: Apply garment overlay

**Garment Routes** (`app/routes/garments.py`)
- `GET /garments`: List available garments
- `GET /garments/{id}`: Get specific garment

## Data Flow

### Try-On Request Flow

```
1. User uploads image
   └─> Frontend converts to base64

2. Frontend calls /tryon_overlay
   └─> Sends image_data + garment_id

3. Backend processes:
   a. Decode base64 image
   b. Resize to max 1024px
   c. Detect pose with MediaPipe
   d. Load garment PNG
   e. Calculate scaling factors
   f. Apply transformations
   g. Alpha blend overlay
   h. Encode result to base64

4. Frontend receives result
   └─> Displays with slider comparison
```

### Processing Pipeline

```
Input Image (Base64)
      ↓
[Decode & Resize]
      ↓
[MediaPipe Pose Detection]
      ↓
Keypoints {shoulders, hips, torso}
      ↓
[Calculate Measurements]
      ↓
Shoulder Width, Torso Height
      ↓
[Load & Resize Garment]
      ↓
Garment Image (RGBA)
      ↓
[Apply Transformations]
 - Scale to body size
 - Rotate to match shoulder angle
 - Position at torso center
      ↓
[Alpha Blending]
      ↓
Result Image (Base64)
```

## Key Algorithms

### Pose Detection

Uses MediaPipe Pose with 33 landmarks. We extract:
- Landmark 11: Left Shoulder
- Landmark 12: Right Shoulder
- Landmark 23: Left Hip
- Landmark 24: Right Hip

Calculates:
- Shoulder width: `|right_shoulder.x - left_shoulder.x|`
- Torso height: `|shoulder_center.y - hip_center.y|`
- Confidence: `min(all_landmark_visibilities)`

### Garment Scaling

```python
shoulder_width_px = shoulder_width_norm * image_width
target_garment_width = shoulder_width_px * 2.2  # Scale factor
target_garment_height = torso_height_px * 1.5

# Maintain aspect ratio
if garment_aspect > target_aspect:
    scale_by_width()
else:
    scale_by_height()
```

### Affine Transformation

```python
# Calculate shoulder tilt angle
tilt = arctan2(
    (right_shoulder.y - left_shoulder.y) * height,
    shoulder_width * width
)

# Apply rotation matrix
M = getRotationMatrix2D(center, tilt_angle, scale=1.0)
warped = warpAffine(garment, M, size)
```

### Alpha Blending

```python
# Extract alpha channel
alpha = overlay[:, :, 3] / 255.0

# Blend RGB channels
result = background * (1 - alpha) + overlay_rgb * alpha
```

## Performance Optimizations

### Backend
1. **Image Resizing**: Auto-resize to max 1024px width
2. **Static Image Mode**: MediaPipe processes single frames
3. **Model Complexity**: Set to 1 (medium) for speed/accuracy balance
4. **CV2 Interpolation**: Use INTER_AREA for downscaling (faster)
5. **No GPU**: CPU-only processing works well on Apple Silicon

### Frontend
1. **Lazy Loading**: Components load on demand
2. **Image Compression**: JPEG encoding at 90% quality
3. **Async API**: Non-blocking calls with loading states
4. **Canvas Rendering**: Hardware-accelerated image display

## Apple Silicon Optimization

### Why It Works Well on M-Series

1. **Unified Memory**: Fast image transfer
2. **High-Performance Cores**: Efficient OpenCV operations
3. **MediaPipe ARM Support**: Native ARM64 builds
4. **NumPy Acceleration**: Uses Accelerate framework

### Performance Targets

| Operation | Target Time | Typical Time (M1) |
|-----------|-------------|-------------------|
| Pose Detection | < 0.5s | 0.3-0.4s |
| Overlay Rendering | < 1.0s | 0.6-0.8s |
| **Total** | **< 2.0s** | **1.0-1.5s** |

## Security Considerations

### Current Implementation
- CORS limited to localhost
- No authentication (prototype)
- File size limits in browser
- Input validation on file types

### Production Recommendations
- Add API authentication (JWT)
- Rate limiting
- Input sanitization
- File size limits on backend
- HTTPS only
- CSP headers

## Scalability

### Current Limitations
- Single-threaded processing
- No request queuing
- In-memory processing only
- No caching

### Production Improvements
- Add Redis for result caching
- Use Celery for async processing
- Load balancer for multiple backend instances
- CDN for garment images
- Database for garment catalog

## Testing Strategy

### Backend Tests
```bash
pytest backend/tests/
```

Test coverage:
- Pose detection with various poses
- Overlay with different garment sizes
- Edge cases (no pose detected, invalid images)
- API endpoint responses

### Frontend Tests
```bash
npm test
```

Test coverage:
- Component rendering
- API service mocking
- User interactions
- Error handling

## Deployment

### Backend Deployment
```bash
# Using Gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker

# Using Docker
docker build -t ar-tryon-backend .
docker run -p 8000:8000 ar-tryon-backend
```

### Frontend Deployment
```bash
npm run build
# Serve dist/ with nginx, Vercel, or Netlify
```

## Future Architecture Considerations

### Planned Enhancements
1. **Real-time Video Mode**: WebRTC streaming
2. **Multi-person Support**: Detect multiple people
3. **3D Garment Models**: Use Three.js for 3D rendering
4. **ML Size Recommendations**: Predict garment fit
5. **Social Sharing**: Export and share results

### Technology Upgrades
- TensorFlow.js for browser-side processing
- WebGPU for faster rendering
- WebAssembly for performance-critical code
- Service Workers for offline support
