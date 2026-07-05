"""Pose detection service using MediaPipe"""
import cv2
import numpy as np
from typing import Optional, Dict, Tuple
from mediapipe.tasks.python.vision import pose_landmarker
from mediapipe.tasks import python
from mediapipe import Image, ImageFormat

class PoseService:
    """Handles pose detection using MediaPipe Pose"""

    def __init__(self):
        # Get model path
        import os
        model_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            'models', 'pose_landmarker_lite.task'
        )

        # Create pose landmarker options
        base_options = python.BaseOptions(model_asset_path=model_path)
        options = pose_landmarker.PoseLandmarkerOptions(
            base_options=base_options,
            running_mode=python.vision.RunningMode.IMAGE,
            num_poses=1,
            min_pose_detection_confidence=0.5,
            min_pose_presence_confidence=0.5,
            min_tracking_confidence=0.5
        )

        # Create the pose landmarker
        self.landmarker = pose_landmarker.PoseLandmarker.create_from_options(options)
        self.PoseLandmark = pose_landmarker.PoseLandmark

    def detect_pose(self, image: np.ndarray) -> Optional[Dict]:
        """
        Detect pose landmarks in image

        Args:
            image: Input image as numpy array (BGR format)

        Returns:
            Dictionary containing normalized keypoints and confidence
        """
        # Convert BGR to RGB
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        # Create MediaPipe Image object
        mp_image = Image(image_format=ImageFormat.SRGB, data=image_rgb)

        # Detect pose
        detection_result = self.landmarker.detect(mp_image)

        if not detection_result.pose_landmarks or len(detection_result.pose_landmarks) == 0:
            return None

        # Get first pose landmarks
        landmarks = detection_result.pose_landmarks[0]
        h, w = image.shape[:2]

        # Extract key points - using index values for landmarks
        left_shoulder = landmarks[self.PoseLandmark.LEFT_SHOULDER]
        right_shoulder = landmarks[self.PoseLandmark.RIGHT_SHOULDER]
        left_hip = landmarks[self.PoseLandmark.LEFT_HIP]
        right_hip = landmarks[self.PoseLandmark.RIGHT_HIP]

        # Calculate torso center
        torso_center_x = (left_shoulder.x + right_shoulder.x + left_hip.x + right_hip.x) / 4
        torso_center_y = (left_shoulder.y + right_shoulder.y + left_hip.y + right_hip.y) / 4

        # Get visibility scores
        visibility_scores = [
            left_shoulder.visibility,
            right_shoulder.visibility,
            left_hip.visibility,
            right_hip.visibility
        ]

        keypoints = {
            "shoulders": {
                "left": {"x": left_shoulder.x, "y": left_shoulder.y, "z": left_shoulder.z},
                "right": {"x": right_shoulder.x, "y": right_shoulder.y, "z": right_shoulder.z},
                "width": abs(right_shoulder.x - left_shoulder.x),
                "center_x": (left_shoulder.x + right_shoulder.x) / 2,
                "center_y": (left_shoulder.y + right_shoulder.y) / 2
            },
            "hips": {
                "left": {"x": left_hip.x, "y": left_hip.y, "z": left_hip.z},
                "right": {"x": right_hip.x, "y": right_hip.y, "z": right_hip.z},
                "width": abs(right_hip.x - left_hip.x),
                "center_x": (left_hip.x + right_hip.x) / 2,
                "center_y": (left_hip.y + right_hip.y) / 2
            },
            "torso": {
                "center_x": torso_center_x,
                "center_y": torso_center_y,
                "height": abs(torso_center_y - (left_shoulder.y + right_shoulder.y) / 2) +
                         abs((left_hip.y + right_hip.y) / 2 - torso_center_y)
            },
            "confidence": min(visibility_scores)
        }

        return keypoints

    def get_torso_bbox(self, keypoints: Dict, image_shape: Tuple[int, int]) -> Tuple[int, int, int, int]:
        """
        Calculate torso bounding box from keypoints

        Args:
            keypoints: Detected pose keypoints (normalized)
            image_shape: (height, width) of image

        Returns:
            (x, y, width, height) of torso bounding box
        """
        h, w = image_shape

        # Get shoulder and hip positions in pixels
        left_shoulder_x = int(keypoints["shoulders"]["left"]["x"] * w)
        right_shoulder_x = int(keypoints["shoulders"]["right"]["x"] * w)
        shoulder_y = int(keypoints["shoulders"]["center_y"] * h)

        left_hip_x = int(keypoints["hips"]["left"]["x"] * w)
        right_hip_x = int(keypoints["hips"]["right"]["x"] * w)
        hip_y = int(keypoints["hips"]["center_y"] * h)

        # Calculate bounding box with padding
        x_min = min(left_shoulder_x, left_hip_x)
        x_max = max(right_shoulder_x, right_hip_x)
        y_min = shoulder_y
        y_max = hip_y

        # Add padding (10%)
        padding_x = int((x_max - x_min) * 0.1)
        padding_y = int((y_max - y_min) * 0.1)

        x = max(0, x_min - padding_x)
        y = max(0, y_min - padding_y)
        width = min(w - x, x_max - x_min + 2 * padding_x)
        height = min(h - y, y_max - y_min + 2 * padding_y)

        return x, y, width, height

    def __del__(self):
        """Cleanup"""
        if hasattr(self, 'landmarker'):
            self.landmarker.close()
