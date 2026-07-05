# Quick Start Guide

## Installation (First Time Only)

### 1. Backend Setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python create_sample_garments.py
```

### 2. Frontend Setup
```bash
cd frontend
npm install
```

## Running the Application

### Option 1: Auto Start (Recommended)
```bash
./start.sh
```

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

## Access the App

Open browser: **http://localhost:5173**

## First Test

1. Click "Start Try-On"
2. Upload a photo (front-facing person, full torso visible)
   - Or use `backend/test_person.jpg` if you created it
3. Select a garment from the sidebar
4. Click "Try On"
5. Wait 1-2 seconds
6. Use slider to compare before/after

## Creating Sample Images

**Test person image:**
```bash
cd backend
source venv/bin/activate
python download_test_image.py
```

**Sample garments:**
```bash
cd backend
source venv/bin/activate
python create_sample_garments.py
```

## Stopping the App

- If using `./start.sh`: Press **Ctrl+C**
- If manual: Press **Ctrl+C** in each terminal

## Troubleshooting

**Port already in use:**
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Kill process on port 5173
lsof -ti:5173 | xargs kill -9
```

**Module not found:**
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

**Dependencies issues:**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

## Tips for Best Results

1. Use clear, front-facing photos
2. Ensure good lighting
3. Full torso should be visible
4. Person should be standing straight
5. Avoid cluttered backgrounds

## Next Steps

- Add your own garment images (PNG with transparency)
- Customize colors in `frontend/tailwind.config.js`
- Adjust overlay positioning in `backend/app/services/overlay_service.py`
- Add more garments to catalog in `backend/app/routes/garments.py`
