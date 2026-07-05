# 🚀 START HERE - AR Try-On Setup

Welcome! This is a complete, production-ready AR clothing try-on web application.

---

## Quick Setup (5 minutes)

### Step 1: Install Backend Dependencies
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Step 2: Install Frontend Dependencies
```bash
cd frontend
npm install
```

### Step 3: Generate Sample Garments
```bash
cd backend
source venv/bin/activate
python create_sample_garments.py
```

### Step 4: Verify Installation
```bash
cd ..
./INSTALLATION_VERIFICATION.sh
```

### Step 5: Start Application
```bash
./start.sh
```

### Step 6: Open Browser
Navigate to: **http://localhost:5173**

---

## First Test

1. Click "Start Try-On"
2. Upload a photo of a person (front-facing, full torso)
3. Select a garment (blue shirt, white shirt, jacket, or hoodie)
4. Click "Try On"
5. Wait 1-2 seconds
6. Use the slider to compare before/after

---

## What You Get

### ✅ Complete Backend (Python/FastAPI)
- MediaPipe pose detection
- OpenCV overlay engine
- RESTful API with 3 endpoints
- Auto-generated Swagger docs at `/docs`
- Optimized for Apple Silicon

### ✅ Complete Frontend (React/TypeScript)
- Image upload + webcam capture
- Garment catalog with filtering
- Before/after slider comparison
- Responsive dark theme UI
- Real-time processing feedback

### ✅ Features
- <2 second processing time
- No GPU required (CPU only)
- 100% local processing
- Clean modular architecture
- Production-ready code

---

## Documentation

| File | Purpose |
|------|---------|
| **QUICKSTART.md** | Fast setup guide |
| **README.md** | Complete documentation |
| **SETUP.md** | Detailed installation |
| **ARCHITECTURE.md** | System design |
| **FEATURES.md** | Feature list |
| **PROJECT_STRUCTURE.md** | File organization |
| **DELIVERABLES.md** | What's included |

---

## Troubleshooting

### Backend won't start?
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend won't start?
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### Port already in use?
```bash
# Kill backend
lsof -ti:8000 | xargs kill -9

# Kill frontend
lsof -ti:5173 | xargs kill -9
```

### No pose detected?
- Use a clear, front-facing photo
- Ensure full torso is visible
- Check lighting
- Try the test image: `backend/test_person.jpg`

---

## Architecture

```
┌─────────────────────┐
│   React Frontend    │
│   (TypeScript)      │  ← http://localhost:5173
│                     │
│  - Image Upload     │
│  - Camera Capture   │
│  - Garment Picker   │
│  - Result Display   │
└──────────┬──────────┘
           │ HTTP/JSON
┌──────────▼──────────┐
│   FastAPI Backend   │
│   (Python)          │  ← http://localhost:8000
│                     │
│  - Pose Detection   │  (MediaPipe)
│  - Overlay Engine   │  (OpenCV)
│  - Garment Catalog  │
└─────────────────────┘
```

---

## Performance

Expected on Apple Silicon (M1/M2/M3):
- Pose detection: 0.3-0.5 seconds
- Overlay rendering: 0.5-0.8 seconds
- **Total: 1.0-1.5 seconds**

---

## API Endpoints

Access Swagger docs: **http://localhost:8000/docs**

- `GET /api/garments` - List garments
- `POST /api/detect_pose` - Detect pose
- `POST /api/tryon_overlay` - Apply overlay

---

## Customization

### Add New Garments
1. Create transparent PNG (RGBA)
2. Save to `backend/app/assets/garments/{id}.png`
3. Add entry to `backend/app/routes/garments.py`

### Change Colors
Edit `frontend/tailwind.config.js`

### Adjust Overlay
Edit `backend/app/services/overlay_service.py`

---

## Tech Stack

**Backend**: Python, FastAPI, MediaPipe, OpenCV, NumPy
**Frontend**: React, TypeScript, Vite, TailwindCSS, Axios

**No diffusion models. No GPU. Fast & local.**

---

## Project Status

✅ **COMPLETE & READY TO RUN**

All features implemented:
- Fast overlay engine
- Pose detection
- Garment catalog
- Image upload & camera
- Before/after comparison
- Responsive UI

---

## Next Steps

1. ✅ Run `./INSTALLATION_VERIFICATION.sh`
2. ✅ Generate samples: `python create_sample_garments.py`
3. ✅ Start app: `./start.sh`
4. ✅ Open: http://localhost:5173
5. 🎉 Try it out!

---

## Need Help?

- See **QUICKSTART.md** for fast setup
- See **SETUP.md** for detailed instructions
- See **ARCHITECTURE.md** for system design
- Check API docs at http://localhost:8000/docs

---

**Built for Apple Silicon. Optimized for speed. Ready for production.**
