"""Image processing utilities"""
import base64
import cv2
import numpy as np
from typing import Tuple

def decode_base64_image(base64_string: str) -> np.ndarray:
    """
    Decode base64 string to OpenCV image

    Args:
        base64_string: Base64 encoded image string

    Returns:
        OpenCV image (BGR format)
    """
    # Remove data URL prefix if present
    if "," in base64_string:
        base64_string = base64_string.split(",")[1]

    # Decode base64
    img_bytes = base64.b64decode(base64_string)

    # Convert to numpy array
    nparr = np.frombuffer(img_bytes, np.uint8)

    # Decode image
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    return img

def encode_image_to_base64(image: np.ndarray, format: str = ".jpg") -> str:
    """
    Encode OpenCV image to base64 string

    Args:
        image: OpenCV image (BGR format)
        format: Image format (.jpg, .png)

    Returns:
        Base64 encoded string with data URL prefix
    """
    # Encode image
    success, buffer = cv2.imencode(format, image)

    if not success:
        raise ValueError("Failed to encode image")

    # Convert to base64
    img_base64 = base64.b64encode(buffer).decode('utf-8')

    # Add data URL prefix
    mime_type = "image/jpeg" if format == ".jpg" else "image/png"
    data_url = f"data:{mime_type};base64,{img_base64}"

    return data_url

def resize_image(image: np.ndarray, max_width: int = 1024) -> np.ndarray:
    """
    Resize image maintaining aspect ratio

    Args:
        image: Input image
        max_width: Maximum width in pixels

    Returns:
        Resized image
    """
    h, w = image.shape[:2]

    if w <= max_width:
        return image

    aspect_ratio = h / w
    new_width = max_width
    new_height = int(new_width * aspect_ratio)

    resized = cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_AREA)

    return resized
