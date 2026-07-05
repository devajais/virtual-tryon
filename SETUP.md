# Setup Instructions

## Prerequisites

- macOS with Apple Silicon (M1/M2/M3)
- Python 3.9 or higher
- Node.js 18 or higher
- npm or yarn

## Step-by-Step Setup

### 1. Clone/Download Project

```bash
cd ~/Desktop
# Project is in "Virtual Try on" folder
cd "Virtual Try on"
```

### 2. Backend Setup

```bash
# Navigate to backend
cd backend

# Create Python virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Verify installation
python -c "import cv2; import mediapipe; print('Backend dependencies OK')"
```

### 3. Create Sample Garment Images

For testing, you need garment PNG files with transparency. Place them in:
```
backend/app/assets/garments/
```

Required files (based on catalog):
- `shirt_blue_01.png`
- `jacket_black_01.png`
- `hoodie_gray_01.png`
- `shirt_white_01.png`

**Garment Image Specs:**
- Format: PNG with alpha channel (RGBA)
- Size: ~1000x1500 pixels
- Background: Transparent
- Content: Front-facing garment, centered
- No person wearing it

### 4. Frontend Setup

```bash
# Open new terminal
cd frontend

# Install dependencies
npm install

# Verify installation
npm list
```

### 5. Start Backend Server

```bash
# In backend directory with venv activated
cd backend
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

Test: Open browser to `http://localhost:8000/` - should see API info

### 6. Start Frontend Server

```bash
# In new terminal, in frontend directory
cd frontend
npm run dev
```

You should see:
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

### 7. Test the Application

1. Open browser to `http://localhost:5173`
2. Click "Start Try-On"
3. Upload a photo of a person (front-facing, full torso visible)
4. Select a garment from the sidebar
5. Click "Try On"
6. View result with before/after slider

## Testing with Sample Images

### Create Test Image Script

Save as `backend/create_test_image.py`:

```python
import cv2
import numpy as np

# Create a simple colored rectangle as a test garment
img = np.zeros((1500, 1000, 4), dtype=np.uint8)

# Draw a shirt-like shape
cv2.rectangle(img, (200, 100), (800, 1000), (100, 150, 255, 255), -1)  # Blue shirt
cv2.rectangle(img, (300, 200), (700, 400), (100, 150, 255, 200), -1)  # Lighter chest area

cv2.imwrite('app/assets/garments/shirt_blue_01.png', img)
print('Created test garment image')
```

Run:
```bash
cd backend
python create_test_image.py
```

## Troubleshooting

### Python Module Not Found
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Node Modules Error
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Port Already in Use
Backend:
```bash
lsof -ti:8000 | xargs kill -9
```

Frontend:
```bash
lsof -ti:5173 | xargs kill -9
```

### CORS Error
Ensure backend is running and CORS settings in `backend/main.py` include:
```python
allow_origins=["http://localhost:5173"]
```

### MediaPipe Installation Issues on Mac
```bash
pip install --upgrade pip
pip install mediapipe --no-cache-dir
```

### Camera Not Working
- Check browser permissions
- Try Safari if Chrome doesn't work
- Use image upload instead

## Production Deployment

### Backend (Example with Gunicorn)
```bash
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Frontend Build
```bash
cd frontend
npm run build
# Serve dist/ folder with nginx or similar
```

## Performance Verification

Expected processing times on M1/M2 Mac:
- Pose detection: 0.3-0.6 seconds
- Overlay rendering: 0.5-0.8 seconds
- Total: 1.0-1.5 seconds

If slower:
- Check image resolution (should auto-resize to 1024px)
- Verify no other heavy processes running
- Check Activity Monitor for CPU usage

## Next Steps

1. Add real garment images (PNG with transparency)
2. Test with various person photos
3. Adjust overlay positioning in `overlay_service.py` if needed
4. Customize UI colors in `tailwind.config.js`
5. Add more garments to catalog in `garments.py`

## Support

For issues:
1. Check console logs (browser & terminal)
2. Verify all services are running
3. Test API endpoints directly
4. Review error messages
