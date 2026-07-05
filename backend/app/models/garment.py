"""Data models for garments"""
from pydantic import BaseModel
from typing import Literal

class Garment(BaseModel):
    id: str
    name: str
    image_url: str
    category: Literal["shirt", "jacket", "dress", "hoodie"]

class PoseKeypoints(BaseModel):
    shoulders: dict
    hips: dict
    torso: dict
    confidence: float

class TryOnRequest(BaseModel):
    image_data: str  # base64 encoded
    garment_id: str

class TryOnResponse(BaseModel):
    result_image: str  # base64 encoded
    processing_time: float
    success: bool
    message: str = ""
