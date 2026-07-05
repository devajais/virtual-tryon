"""
FastAPI backend for AR Clothing Try-On
Optimized for Apple Silicon (M-series)
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import pose, tryon, garments

app = FastAPI(
    title="AR Clothing Try-On API",
    description="Fast clothing overlay using MediaPipe and OpenCV",
    version="1.0.0"
)

# CORS configuration for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(pose.router, prefix="/api", tags=["pose"])
app.include_router(tryon.router, prefix="/api", tags=["tryon"])
app.include_router(garments.router, prefix="/api", tags=["garments"])

@app.get("/")
async def root():
    return {
        "message": "AR Clothing Try-On API",
        "status": "online",
        "endpoints": [
            "/api/detect_pose",
            "/api/tryon_overlay",
            "/api/garments"
        ]
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
