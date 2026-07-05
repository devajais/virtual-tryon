"""Try-on overlay endpoints"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.pose_service import PoseService
from app.services.advanced_overlay_service import AdvancedOverlayService
from app.utils.image_utils import decode_base64_image, encode_image_to_base64, resize_image
import time
import os

router = APIRouter()
pose_service = PoseService()
overlay_service = AdvancedOverlayService()

class TryOnRequest(BaseModel):
    image_data: str
    garment_id: str

class TryOnResponse(BaseModel):
    result_image: str
    processing_time: float
    success: bool
    message: str = ""

@router.post("/tryon_overlay", response_model=TryOnResponse)
async def tryon_overlay(request: TryOnRequest):
    """
    Apply garment overlay to person image

    Args:
        image_data: Base64 encoded person image
        garment_id: ID of garment to overlay

    Returns:
        Result image with garment overlayed
    """
    start_time = time.time()

    try:
        # Decode person image
        person_image = decode_base64_image(request.image_data)

        if person_image is None:
            raise HTTPException(status_code=400, detail="Failed to decode image")

        # Resize for faster processing
        person_image = resize_image(person_image, max_width=1024)

        # Detect pose
        keypoints = pose_service.detect_pose(person_image)

        if keypoints is None:
            return TryOnResponse(
                result_image="",
                processing_time=time.time() - start_time,
                success=False,
                message="No pose detected. Please upload an image with a clearly visible person."
            )

        # Load garment image
        garment_path = f"app/assets/garments/{request.garment_id}.png"

        if not os.path.exists(garment_path):
            raise HTTPException(status_code=404, detail=f"Garment not found: {request.garment_id}")

        garment_image = overlay_service.load_garment_image(garment_path)

        # Apply overlay
        result_image = overlay_service.overlay_garment(
            person_image,
            garment_image,
            keypoints
        )

        # Encode result
        result_base64 = encode_image_to_base64(result_image, format=".jpg")

        processing_time = time.time() - start_time

        return TryOnResponse(
            result_image=result_base64,
            processing_time=processing_time,
            success=True,
            message=f"Try-on completed in {processing_time:.2f}s"
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Try-on failed: {str(e)}")
