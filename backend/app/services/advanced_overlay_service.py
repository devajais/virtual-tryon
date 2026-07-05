"""
Advanced clothing overlay service with improved warping and fitting
Uses Thin Plate Spline warping for realistic garment deformation
"""
import cv2
import numpy as np
from typing import Tuple, Dict
from PIL import Image

class AdvancedOverlayService:
    """Handles advanced clothing overlay with TPS warping"""

    def __init__(self):
        self.tps_solver = cv2.createThinPlateSplineShapeTransformer()

    def overlay_garment(
        self,
        person_image: np.ndarray,
        garment_image: np.ndarray,
        keypoints: Dict
    ) -> np.ndarray:
        """
        Overlay garment onto person image using advanced warping

        Args:
            person_image: Original person image (BGR)
            garment_image: Garment image with transparency (RGBA)
            keypoints: Detected pose keypoints

        Returns:
            Result image with garment overlayed
        """
        h, w = person_image.shape[:2]

        # Calculate body measurements in pixels
        measurements = self._calculate_body_measurements(keypoints, w, h)

        # Prepare garment with proper sizing
        garment_prepared = self._prepare_garment(
            garment_image,
            measurements
        )

        # Create anchor points for warping
        src_points, dst_points = self._create_warp_points(
            garment_prepared,
            keypoints,
            measurements,
            w, h
        )

        # Apply Thin Plate Spline warping for natural fit
        garment_warped = self._apply_tps_warp(
            garment_prepared,
            src_points,
            dst_points,
            (w, h)
        )

        # Calculate optimal placement position
        placement_x, placement_y = self._calculate_placement(
            keypoints, measurements, w, h
        )

        # Blend with advanced alpha compositing
        result = self._advanced_blend(
            person_image,
            garment_warped,
            placement_x,
            placement_y,
            keypoints,
            measurements
        )

        return result

    def _calculate_body_measurements(self, keypoints: Dict, w: int, h: int) -> Dict:
        """Calculate detailed body measurements from keypoints"""
        measurements = {}

        # Shoulder measurements
        shoulder_width = keypoints["shoulders"]["width"] * w
        shoulder_center_x = keypoints["shoulders"]["center_x"] * w
        shoulder_center_y = keypoints["shoulders"]["center_y"] * h

        # Hip measurements
        hip_width = keypoints["hips"]["width"] * w
        hip_center_x = keypoints["hips"]["center_x"] * w
        hip_center_y = keypoints["hips"]["center_y"] * h

        # Torso measurements
        torso_height = abs(hip_center_y - shoulder_center_y)
        torso_width = max(shoulder_width, hip_width)

        # Calculate chest width (slightly smaller than shoulders)
        chest_width = shoulder_width * 0.95

        measurements.update({
            'shoulder_width': shoulder_width,
            'shoulder_center': (shoulder_center_x, shoulder_center_y),
            'hip_width': hip_width,
            'hip_center': (hip_center_x, hip_center_y),
            'torso_height': torso_height,
            'torso_width': torso_width,
            'chest_width': chest_width,
            'left_shoulder': (keypoints["shoulders"]["left"]["x"] * w,
                            keypoints["shoulders"]["left"]["y"] * h),
            'right_shoulder': (keypoints["shoulders"]["right"]["x"] * w,
                             keypoints["shoulders"]["right"]["y"] * h),
            'left_hip': (keypoints["hips"]["left"]["x"] * w,
                        keypoints["hips"]["left"]["y"] * h),
            'right_hip': (keypoints["hips"]["right"]["x"] * w,
                         keypoints["hips"]["right"]["y"] * h),
        })

        return measurements

    def _prepare_garment(self, garment: np.ndarray, measurements: Dict) -> np.ndarray:
        """Prepare garment with proper sizing based on body measurements"""
        g_h, g_w = garment.shape[:2]

        # Calculate target dimensions
        # Make garment wider for natural draping
        target_width = int(measurements['shoulder_width'] * 2.5)
        target_height = int(measurements['torso_height'] * 1.6)

        # Maintain garment aspect ratio
        garment_aspect = g_w / g_h
        target_aspect = target_width / target_height

        if garment_aspect > target_aspect:
            # Garment is wider - scale by width
            new_width = target_width
            new_height = int(target_width / garment_aspect)
        else:
            # Garment is taller - scale by height
            new_height = target_height
            new_width = int(target_height * garment_aspect)

        # Resize with high-quality interpolation
        garment_resized = cv2.resize(
            garment,
            (new_width, new_height),
            interpolation=cv2.INTER_LANCZOS4
        )

        return garment_resized

    def _create_warp_points(
        self,
        garment: np.ndarray,
        keypoints: Dict,
        measurements: Dict,
        img_w: int,
        img_h: int
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Create source and destination points for TPS warping
        Maps garment landmarks to body landmarks
        """
        g_h, g_w = garment.shape[:2]

        # Define source points on garment (standardized positions)
        # These represent key points on the garment that should align with body
        src_points = np.array([
            # Shoulders
            [g_w * 0.2, g_h * 0.12],   # Left shoulder
            [g_w * 0.8, g_h * 0.12],   # Right shoulder

            # Chest level
            [g_w * 0.25, g_h * 0.35],  # Left chest
            [g_w * 0.75, g_h * 0.35],  # Right chest

            # Waist level
            [g_w * 0.28, g_h * 0.65],  # Left waist
            [g_w * 0.72, g_h * 0.65],  # Right waist

            # Hip level
            [g_w * 0.30, g_h * 0.90],  # Left hip
            [g_w * 0.70, g_h * 0.90],  # Right hip

            # Center line anchors for vertical alignment
            [g_w * 0.5, g_h * 0.12],   # Top center
            [g_w * 0.5, g_h * 0.5],    # Middle center
            [g_w * 0.5, g_h * 0.90],   # Bottom center
        ], dtype=np.float32)

        # Define destination points on body (where garment should fit)
        shoulder_l = measurements['left_shoulder']
        shoulder_r = measurements['right_shoulder']
        hip_l = measurements['left_hip']
        hip_r = measurements['right_hip']

        # Calculate intermediate points
        chest_y = shoulder_l[1] + measurements['torso_height'] * 0.3
        waist_y = shoulder_l[1] + measurements['torso_height'] * 0.6

        # Add slight outward curve for natural draping
        chest_offset = measurements['chest_width'] * 0.15
        waist_offset = measurements['chest_width'] * 0.12

        dst_points = np.array([
            # Shoulders - exact match
            [shoulder_l[0], shoulder_l[1]],
            [shoulder_r[0], shoulder_r[1]],

            # Chest - slightly wider
            [shoulder_l[0] - chest_offset, chest_y],
            [shoulder_r[0] + chest_offset, chest_y],

            # Waist - slight taper
            [shoulder_l[0] - waist_offset, waist_y],
            [shoulder_r[0] + waist_offset, waist_y],

            # Hips - follow body shape
            [hip_l[0], hip_l[1]],
            [hip_r[0], hip_r[1]],

            # Center line
            [(shoulder_l[0] + shoulder_r[0]) / 2, shoulder_l[1]],
            [(shoulder_l[0] + shoulder_r[0]) / 2, chest_y + (waist_y - chest_y) / 2],
            [(hip_l[0] + hip_r[0]) / 2, hip_l[1]],
        ], dtype=np.float32)

        return src_points, dst_points

    def _apply_tps_warp(
        self,
        garment: np.ndarray,
        src_points: np.ndarray,
        dst_points: np.ndarray,
        output_size: Tuple[int, int]
    ) -> np.ndarray:
        """Apply Thin Plate Spline warping for natural garment deformation"""
        g_h, g_w = garment.shape[:2]
        out_w, out_h = output_size

        # Create output image
        result = np.zeros((out_h, out_w, 4), dtype=np.uint8)

        # For TPS warping, we use a grid-based approach
        # Create meshgrid for output image
        grid_x, grid_y = np.meshgrid(
            np.arange(out_w, dtype=np.float32),
            np.arange(out_h, dtype=np.float32)
        )

        # Calculate TPS warping matrix
        # Using inverse mapping for better quality
        try:
            # Calculate transformation using perspective-like deformation
            # with smooth interpolation between control points

            # For each output pixel, find corresponding source pixel
            for i in range(len(dst_points)):
                dst_pt = dst_points[i]
                src_pt = src_points[i]

                # Calculate influence radius
                influence = 100  # pixels

                # Calculate distance from current point to all destination points
                dist_x = grid_x - dst_pt[0]
                dist_y = grid_y - dst_pt[1]
                dist = np.sqrt(dist_x**2 + dist_y**2) + 1e-10

                # Calculate weights using RBF
                weight = np.exp(-(dist**2) / (2 * influence**2))

                # Apply displacement
                if i == 0:  # First point
                    map_x = grid_x + weight * (src_pt[0] - dst_pt[0])
                    map_y = grid_y + weight * (src_pt[1] - dst_pt[1])
                    total_weight = weight
                else:
                    map_x += weight * (src_pt[0] - dst_pt[0])
                    map_y += weight * (src_pt[1] - dst_pt[1])
                    total_weight += weight

            # Normalize
            map_x = map_x / (total_weight + 1e-10)
            map_y = map_y / (total_weight + 1e-10)

            # Remap garment
            result = cv2.remap(
                garment,
                map_x,
                map_y,
                cv2.INTER_LINEAR,
                borderMode=cv2.BORDER_CONSTANT,
                borderValue=(0, 0, 0, 0)
            )

        except Exception as e:
            print(f"TPS warp failed, using perspective: {e}")
            # Fallback to perspective transform using corner points
            src_corners = src_points[[0, 1, 7, 6]]  # Top-left, top-right, bottom-right, bottom-left
            dst_corners = dst_points[[0, 1, 7, 6]]

            # Calculate perspective matrix
            M = cv2.getPerspectiveTransform(src_corners, dst_corners)

            # Warp garment
            result = cv2.warpPerspective(
                garment,
                M,
                output_size,
                flags=cv2.INTER_LINEAR,
                borderMode=cv2.BORDER_CONSTANT,
                borderValue=(0, 0, 0, 0)
            )

        return result

    def _calculate_placement(
        self,
        keypoints: Dict,
        measurements: Dict,
        w: int,
        h: int
    ) -> Tuple[int, int]:
        """Calculate optimal placement position for garment"""
        # Place at shoulder level, centered on torso
        x = 0  # Already positioned by warp
        y = 0  # Already positioned by warp
        return x, y

    def _advanced_blend(
        self,
        background: np.ndarray,
        overlay: np.ndarray,
        x: int,
        y: int,
        keypoints: Dict,
        measurements: Dict
    ) -> np.ndarray:
        """
        Advanced alpha blending with edge feathering and lighting adjustment
        """
        bg_h, bg_w = background.shape[:2]

        # Since warping already positions the garment, we don't offset
        # Just blend directly
        result = background.copy()

        # Extract overlay components
        if overlay.shape[2] == 4:
            overlay_rgb = overlay[:, :, :3]
            alpha = overlay[:, :, 3].astype(float) / 255.0
        else:
            overlay_rgb = overlay
            alpha = np.ones(overlay.shape[:2], dtype=float)

        # Feather edges for smooth transition
        alpha_feathered = cv2.GaussianBlur(alpha, (5, 5), 2)

        # Apply lighting adjustment based on body position
        # Darken areas that would be in shadow
        lighting = np.ones_like(alpha_feathered)

        # Add subtle shadow gradient (darker at bottom)
        for i in range(overlay.shape[0]):
            lighting[i, :] *= (1.0 - i / overlay.shape[0] * 0.15)

        # Combine alpha with lighting
        final_alpha = alpha_feathered * lighting
        final_alpha = np.expand_dims(final_alpha, axis=2)

        # Ensure dimensions match
        if result.shape[:2] == overlay_rgb.shape[:2]:
            # Direct blend
            result = (result * (1 - final_alpha) + overlay_rgb * final_alpha).astype(np.uint8)
        else:
            # Need to handle size mismatch
            result = background.copy()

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
