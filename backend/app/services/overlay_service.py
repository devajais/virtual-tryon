"""Fast clothing overlay service using OpenCV"""
import cv2
import numpy as np
from typing import Tuple, Dict
from PIL import Image
import io

class OverlayService:
    """Handles fast clothing overlay using affine transformations"""

    def __init__(self):
        pass

    def overlay_garment(
        self,
        person_image: np.ndarray,
        garment_image: np.ndarray,
        keypoints: Dict
    ) -> np.ndarray:
        """
        Overlay garment onto person image using pose keypoints

        Args:
            person_image: Original person image (BGR)
            garment_image: Garment image with transparency (RGBA)
            keypoints: Detected pose keypoints

        Returns:
            Result image with garment overlayed
        """
        h, w = person_image.shape[:2]

        # Calculate shoulder width in pixels
        shoulder_width_norm = keypoints["shoulders"]["width"]
        shoulder_width_px = int(shoulder_width_norm * w)

        # Calculate torso height in pixels
        shoulder_center_y = keypoints["shoulders"]["center_y"]
        hip_center_y = keypoints["hips"]["center_y"]
        torso_height_px = int(abs(hip_center_y - shoulder_center_y) * h)

        # Resize garment to match body proportions
        # Make garment slightly wider for better fit
        target_width = int(shoulder_width_px * 2.2)
        target_height = int(torso_height_px * 1.5)

        garment_resized = self._resize_garment(garment_image, target_width, target_height)

        # Calculate placement position (center on torso)
        torso_center_x = int(keypoints["torso"]["center_x"] * w)
        torso_center_y = int((shoulder_center_y + hip_center_y) / 2 * h)

        # Adjust position to place garment at shoulders
        placement_x = torso_center_x - target_width // 2
        placement_y = int(shoulder_center_y * h) - int(target_height * 0.15)

        # Apply slight perspective warp based on shoulder angle
        garment_warped = self._apply_perspective_warp(
            garment_resized,
            keypoints,
            w,
            h
        )

        # Blend garment onto person image
        result = self._blend_images(
            person_image,
            garment_warped,
            placement_x,
            placement_y
        )

        return result

    def _resize_garment(
        self,
        garment: np.ndarray,
        target_width: int,
        target_height: int
    ) -> np.ndarray:
        """Resize garment maintaining aspect ratio"""
        h, w = garment.shape[:2]
        aspect = w / h
        target_aspect = target_width / target_height

        if aspect > target_aspect:
            # Garment is wider
            new_width = target_width
            new_height = int(target_width / aspect)
        else:
            # Garment is taller
            new_height = target_height
            new_width = int(target_height * aspect)

        resized = cv2.resize(garment, (new_width, new_height), interpolation=cv2.INTER_AREA)
        return resized

    def _apply_perspective_warp(
        self,
        garment: np.ndarray,
        keypoints: Dict,
        image_w: int,
        image_h: int
    ) -> np.ndarray:
        """Apply subtle perspective warp to match body angle"""
        h, w = garment.shape[:2]

        # Calculate shoulder tilt
        left_shoulder_y = keypoints["shoulders"]["left"]["y"]
        right_shoulder_y = keypoints["shoulders"]["right"]["y"]
        tilt_angle = np.arctan2(
            (right_shoulder_y - left_shoulder_y) * image_h,
            keypoints["shoulders"]["width"] * image_w
        ) * 180 / np.pi

        # Apply rotation if tilt is significant
        if abs(tilt_angle) > 2:
            center = (w // 2, h // 2)
            rotation_matrix = cv2.getRotationMatrix2D(center, tilt_angle, 1.0)
            garment = cv2.warpAffine(
                garment,
                rotation_matrix,
                (w, h),
                flags=cv2.INTER_LINEAR,
                borderMode=cv2.BORDER_CONSTANT,
                borderValue=(0, 0, 0, 0)
            )

        return garment

    def _blend_images(
        self,
        background: np.ndarray,
        overlay: np.ndarray,
        x: int,
        y: int
    ) -> np.ndarray:
        """Blend overlay image onto background using alpha channel"""
        bg_h, bg_w = background.shape[:2]
        ov_h, ov_w = overlay.shape[:2]

        # Ensure overlay has alpha channel
        if overlay.shape[2] == 3:
            overlay = cv2.cvtColor(overlay, cv2.COLOR_BGR2BGRA)

        # Calculate valid region
        x_start = max(0, x)
        y_start = max(0, y)
        x_end = min(bg_w, x + ov_w)
        y_end = min(bg_h, y + ov_h)

        # Calculate overlay region
        ov_x_start = max(0, -x)
        ov_y_start = max(0, -y)
        ov_x_end = ov_x_start + (x_end - x_start)
        ov_y_end = ov_y_start + (y_end - y_start)

        # Check if overlay is within bounds
        if x_start >= x_end or y_start >= y_end:
            return background

        # Extract regions
        bg_region = background[y_start:y_end, x_start:x_end]
        ov_region = overlay[ov_y_start:ov_y_end, ov_x_start:ov_x_end]

        # Ensure dimensions match
        if bg_region.shape[:2] != ov_region.shape[:2]:
            return background

        # Extract alpha channel and normalize
        alpha = ov_region[:, :, 3:4].astype(float) / 255.0

        # Convert overlay to BGR
        ov_bgr = ov_region[:, :, :3]

        # Blend
        blended = bg_region * (1 - alpha) + ov_bgr * alpha
        blended = blended.astype(np.uint8)

        # Copy result back
        result = background.copy()
        result[y_start:y_end, x_start:x_end] = blended

        return result

    def load_garment_image(self, garment_path: str) -> np.ndarray:
        """Load garment image with transparency"""
        # Load with PIL to preserve alpha
        pil_image = Image.open(garment_path).convert("RGBA")

        # Convert to numpy array
        garment = np.array(pil_image)

        # Convert RGBA to BGRA for OpenCV
        garment = cv2.cvtColor(garment, cv2.COLOR_RGBA2BGRA)

        return garment
