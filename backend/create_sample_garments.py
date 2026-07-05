"""
Script to generate sample garment images for testing
Creates simple colored shapes with transparency
"""
import cv2
import numpy as np
import os

def create_shirt(color_bgr, name):
    """Create a simple shirt-shaped image"""
    img = np.zeros((1500, 1000, 4), dtype=np.uint8)

    # Body of shirt
    pts_body = np.array([
        [250, 150],   # Left shoulder
        [750, 150],   # Right shoulder
        [800, 1200],  # Right bottom
        [200, 1200],  # Left bottom
    ], dtype=np.int32)

    cv2.fillPoly(img, [pts_body], (*color_bgr, 255))

    # Sleeves
    pts_left_sleeve = np.array([
        [250, 150], [150, 200], [180, 450], [250, 400]
    ], dtype=np.int32)
    pts_right_sleeve = np.array([
        [750, 150], [850, 200], [820, 450], [750, 400]
    ], dtype=np.int32)

    cv2.fillPoly(img, [pts_left_sleeve], (*color_bgr, 255))
    cv2.fillPoly(img, [pts_right_sleeve], (*color_bgr, 255))

    # Collar
    cv2.ellipse(img, (500, 150), (80, 40), 0, 0, 180, (*color_bgr, 255), -1)

    # Add some shading for depth
    overlay = img.copy()
    cv2.ellipse(overlay, (500, 600), (200, 300), 0, 0, 360, (*color_bgr, 180), -1)
    img = cv2.addWeighted(img, 0.7, overlay, 0.3, 0)

    return img

def create_jacket(color_bgr, name):
    """Create a simple jacket-shaped image"""
    img = np.zeros((1500, 1000, 4), dtype=np.uint8)

    # Left side
    pts_left = np.array([
        [250, 150], [150, 200], [180, 1200], [400, 1200], [450, 300]
    ], dtype=np.int32)
    cv2.fillPoly(img, [pts_left], (*color_bgr, 255))

    # Right side
    pts_right = np.array([
        [750, 150], [850, 200], [820, 1200], [600, 1200], [550, 300]
    ], dtype=np.int32)
    cv2.fillPoly(img, [pts_right], (*color_bgr, 255))

    # Collar
    cv2.rectangle(img, (450, 150), (550, 400), (*color_bgr, 255), -1)

    # Zipper line
    cv2.line(img, (500, 200), (500, 1100), (200, 200, 200, 255), 8)

    return img

def create_hoodie(color_bgr, name):
    """Create a simple hoodie-shaped image"""
    img = np.zeros((1500, 1000, 4), dtype=np.uint8)

    # Body
    pts_body = np.array([
        [250, 200], [750, 200], [780, 1200], [220, 1200]
    ], dtype=np.int32)
    cv2.fillPoly(img, [pts_body], (*color_bgr, 255))

    # Hood
    cv2.ellipse(img, (500, 200), (180, 120), 0, 0, 180, (*color_bgr, 255), -1)

    # Pocket
    cv2.rectangle(img, (350, 700), (650, 900),
                  (max(0, color_bgr[0]-30), max(0, color_bgr[1]-30), max(0, color_bgr[2]-30), 255), -1)

    # Drawstrings
    cv2.circle(img, (450, 200), 8, (240, 240, 240, 255), -1)
    cv2.circle(img, (550, 200), 8, (240, 240, 240, 255), -1)

    # Sleeves
    pts_left_sleeve = np.array([
        [250, 200], [100, 250], [120, 600], [240, 550]
    ], dtype=np.int32)
    pts_right_sleeve = np.array([
        [750, 200], [900, 250], [880, 600], [760, 550]
    ], dtype=np.int32)

    cv2.fillPoly(img, [pts_left_sleeve], (*color_bgr, 255))
    cv2.fillPoly(img, [pts_right_sleeve], (*color_bgr, 255))

    return img

def main():
    # Create assets directory
    os.makedirs('app/assets/garments', exist_ok=True)

    garments = [
        ('shirt', 'shirt_blue_01', (220, 170, 100)),      # Blue
        ('shirt', 'shirt_white_01', (240, 240, 240)),     # White
        ('jacket', 'jacket_black_01', (40, 40, 40)),      # Black
        ('hoodie', 'hoodie_gray_01', (140, 140, 140)),    # Gray
    ]

    for garment_type, name, color_bgr in garments:
        print(f'Creating {name}...')

        if garment_type == 'shirt':
            img = create_shirt(color_bgr, name)
        elif garment_type == 'jacket':
            img = create_jacket(color_bgr, name)
        elif garment_type == 'hoodie':
            img = create_hoodie(color_bgr, name)

        # Save image
        output_path = f'app/assets/garments/{name}.png'
        cv2.imwrite(output_path, img)
        print(f'  ✓ Saved to {output_path}')

    print('\n✓ All sample garments created successfully!')
    print('\nGenerated files:')
    for _, name, _ in garments:
        print(f'  - app/assets/garments/{name}.png')

if __name__ == '__main__':
    main()
