"""Pose detection endpoints"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.pose_service import PoseService
from app.utils.image_utils import decode_base64_image, resize_image
import time

router = APIRouter()
pose_service = PoseService()

class PoseDetectionRequest(BaseModel):
    image_data: str

class PoseDetectionResponse(BaseModel):
    keypoints: dict
    success: bool
    processing_time: float
    message: str = ""

@router.post("/detect_pose", response_model=PoseDetectionResponse)
async def detect_pose(request: PoseDetectionRequest):
    """
    Detect pose landmarks in uploaded image

    Args:
        image_data: Base64 encoded image

    Returns:
        Detected keypoints and confidence
    """
    start_time = time.time()

    try:
        # Decode image
        image = decode_base64_image(request.image_data)

        if image is None:
            raise HTTPException(status_code=400, detail="Failed to decode image")

        # Resize for faster processing
        image = resize_image(image, max_width=1024)

        # Detect pose
        keypoints = pose_service.detect_pose(image)

        if keypoints is None:
            return PoseDetectionResponse(
                keypoints={},
                success=False,
                processing_time=time.time() - start_time,
                message="No pose detected in image. Please ensure a person is clearly visible."
            )

        processing_time = time.time() - start_time

        return PoseDetectionResponse(
            keypoints=keypoints,
            success=True,
            processing_time=processing_time,
            message=f"Pose detected successfully (confidence: {keypoints['confidence']:.2f})"
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Pose detection failed: {str(e)}")
