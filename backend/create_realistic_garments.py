"""
Create more realistic garment images with proper shapes and transparency
"""
import cv2
import numpy as np
from PIL import Image, ImageDraw
import os

def create_realistic_tshirt(color_rgb, name, style="casual"):
    """Create a realistic t-shirt with proper shape and shading"""
    width, height = 1200, 1600

    # Create transparent image
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img, 'RGBA')

    # Define t-shirt shape with realistic proportions
    if style == "casual":
        # Casual t-shirt - wider, relaxed fit
        body_points = [
            (200, 180),   # Left shoulder outer
            (280, 200),   # Left shoulder inner
            (280, 1400),  # Left bottom
            (920, 1400),  # Right bottom
            (920, 200),   # Right shoulder inner
            (1000, 180),  # Right shoulder outer
        ]

        # Draw body
        draw.polygon(body_points, fill=(*color_rgb, 255))

        # Sleeves
        left_sleeve = [
            (200, 180), (100, 260), (140, 500), (280, 450), (280, 200)
        ]
        right_sleeve = [
            (1000, 180), (1100, 260), (1060, 500), (920, 450), (920, 200)
        ]

        draw.polygon(left_sleeve, fill=(*color_rgb, 255))
        draw.polygon(right_sleeve, fill=(*color_rgb, 255))

        # Neckline
        neck_points = [
            (450, 180), (480, 220), (720, 220), (750, 180)
        ]
        draw.polygon(neck_points, fill=(0, 0, 0, 0))
        draw.ellipse((480, 180, 720, 240), fill=(0, 0, 0, 0))

    elif style == "fitted":
        # Fitted shirt - more tailored
        body_points = [
            (250, 180), (300, 200), (320, 1400),
            (880, 1400), (900, 200), (950, 180)
        ]
        draw.polygon(body_points, fill=(*color_rgb, 255))

        # Shorter sleeves
        left_sleeve = [(250, 180), (180, 240), (210, 400), (300, 380), (300, 200)]
        right_sleeve = [(950, 180), (1020, 240), (990, 400), (900, 380), (900, 200)]

        draw.polygon(left_sleeve, fill=(*color_rgb, 255))
        draw.polygon(right_sleeve, fill=(*color_rgb, 255))

        # Collar
        draw.ellipse((500, 180, 700, 250), fill=(0, 0, 0, 0))

    # Add shading for depth
    img_array = np.array(img)

    # Create shadow gradient
    for y in range(300, height):
        alpha_factor = 1.0 - (y - 300) / (height - 300) * 0.15
        if 280 < img_array[y, :, 3].any():
            mask = img_array[y, :, 3] > 0
            for c in range(3):
                img_array[y, mask, c] = (img_array[y, mask, c] * alpha_factor).astype(np.uint8)

    # Add subtle wrinkles/folds
    cv_img = cv2.cvtColor(img_array, cv2.COLOR_RGBA2BGRA)

    # Center vertical line (fold)
    cv2.line(cv_img, (600, 300), (600, 1300),
             (max(0, color_rgb[2]-30), max(0, color_rgb[1]-30), max(0, color_rgb[0]-30), 180), 3)

    # Side seams
    cv2.line(cv_img, (320, 450), (340, 1350),
             (max(0, color_rgb[2]-40), max(0, color_rgb[1]-40), max(0, color_rgb[0]-40), 160), 2)
    cv2.line(cv_img, (880, 450), (860, 1350),
             (max(0, color_rgb[2]-40), max(0, color_rgb[1]-40), max(0, color_rgb[0]-40), 160), 2)

    return cv_img

def create_realistic_hoodie(color_rgb, name):
    """Create a realistic hoodie with hood and pocket"""
    width, height = 1200, 1700

    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img, 'RGBA')

    # Hood
    hood_points = [
        (400, 100), (300, 180), (350, 280), (850, 280), (900, 180), (800, 100)
    ]
    draw.polygon(hood_points, fill=(*color_rgb, 255))

    # Body
    body_points = [
        (220, 280), (280, 300), (300, 1500),
        (900, 1500), (920, 300), (980, 280)
    ]
    draw.polygon(body_points, fill=(*color_rgb, 255))

    # Sleeves
    left_sleeve = [(220, 280), (120, 350), (150, 700), (280, 650), (280, 300)]
    right_sleeve = [(980, 280), (1080, 350), (1050, 700), (920, 650), (920, 300)]

    draw.polygon(left_sleeve, fill=(*color_rgb, 255))
    draw.polygon(right_sleeve, fill=(*color_rgb, 255))

    # Kangaroo pocket
    darker = tuple(max(0, c - 40) for c in color_rgb)
    draw.rectangle((380, 800, 820, 1100), fill=(*darker, 255))

    # Drawstrings
    draw.ellipse((540, 270, 560, 290), fill=(230, 230, 230, 255))
    draw.ellipse((640, 270, 660, 290), fill=(230, 230, 230, 255))

    # Convert to OpenCV
    img_array = np.array(img)
    cv_img = cv2.cvtColor(img_array, cv2.COLOR_RGBA2BGRA)

    # Add depth shading
    overlay = cv_img.copy()
    cv2.ellipse(overlay, (600, 900), (200, 350), 0, 0, 360,
                (max(0, color_rgb[2]-20), max(0, color_rgb[1]-20), max(0, color_rgb[0]-20), 180), -1)
    cv_img = cv2.addWeighted(cv_img, 0.8, overlay, 0.2, 0)

    return cv_img

def create_realistic_jacket(color_rgb, name):
    """Create a realistic jacket with collar and zipper"""
    width, height = 1200, 1600

    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img, 'RGBA')

    # Left panel
    left_panel = [
        (220, 200), (280, 220), (300, 1400), (200, 1450)
    ]
    draw.polygon(left_panel, fill=(*color_rgb, 255))

    # Right panel
    right_panel = [
        (980, 200), (920, 220), (900, 1400), (1000, 1450)
    ]
    draw.polygon(right_panel, fill=(*color_rgb, 255))

    # Center panels (open jacket look)
    draw.polygon([(300, 220), (500, 280), (480, 1400), (300, 1400)], fill=(*color_rgb, 255))
    draw.polygon([(900, 220), (700, 280), (720, 1400), (900, 1400)], fill=(*color_rgb, 255))

    # Collar
    collar_darker = tuple(max(0, c - 30) for c in color_rgb)
    draw.polygon([(280, 220), (350, 180), (450, 220), (420, 280)], fill=(*collar_darker, 255))
    draw.polygon([(920, 220), (850, 180), (750, 220), (780, 280)], fill=(*collar_darker, 255))

    # Sleeves
    left_sleeve = [(220, 200), (100, 280), (130, 700), (280, 650), (280, 220)]
    right_sleeve = [(980, 200), (1100, 280), (1070, 700), (920, 650), (920, 220)]

    draw.polygon(left_sleeve, fill=(*color_rgb, 255))
    draw.polygon(right_sleeve, fill=(*color_rgb, 255))

    img_array = np.array(img)
    cv_img = cv2.cvtColor(img_array, cv2.COLOR_RGBA2BGRA)

    # Zipper
    cv2.line(cv_img, (600, 280), (600, 1380), (200, 200, 200, 255), 12)
    cv2.circle(cv_img, (600, 300), 25, (180, 180, 180, 255), -1)

    # Pockets
    pocket_color = (max(0, color_rgb[2]-35), max(0, color_rgb[1]-35), max(0, color_rgb[0]-35), 220)
    cv2.rectangle(cv_img, (340, 950), (500, 1150), pocket_color, -1)
    cv2.rectangle(cv_img, (700, 950), (860, 1150), pocket_color, -1)

    return cv_img

def create_formal_shirt(color_rgb, name):
    """Create a formal button-up shirt"""
    width, height = 1200, 1650

    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img, 'RGBA')

    # Shirt body - more tailored
    body_points = [
        (260, 200), (310, 220), (340, 1450),
        (860, 1450), (890, 220), (940, 200)
    ]
    draw.polygon(body_points, fill=(*color_rgb, 255))

    # Sleeves - longer, formal
    left_sleeve = [(260, 200), (150, 260), (120, 850), (310, 800), (310, 220)]
    right_sleeve = [(940, 200), (1050, 260), (1080, 850), (890, 800), (890, 220)]

    draw.polygon(left_sleeve, fill=(*color_rgb, 255))
    draw.polygon(right_sleeve, fill=(*color_rgb, 255))

    # Collar - pointed formal collar
    collar_points = [
        (450, 200), (480, 240), (520, 300), (560, 260),
        (640, 260), (680, 300), (720, 240), (750, 200)
    ]
    draw.polygon(collar_points, fill=(*color_rgb, 255))

    img_array = np.array(img)
    cv_img = cv2.cvtColor(img_array, cv2.COLOR_RGBA2BGRA)

    # Button placket (center strip)
    cv2.rectangle(cv_img, (560, 240), (640, 1400), (*color_rgb, 255), -1)

    # Buttons
    button_positions = [320, 480, 640, 800, 960, 1120, 1280]
    for y in button_positions:
        cv2.circle(cv_img, (600, y), 12, (240, 240, 250, 255), -1)
        cv2.circle(cv_img, (600, y), 12, (180, 180, 190, 255), 2)

    # Pocket
    cv2.rectangle(cv_img, (400, 450), (540, 600),
                  (max(0, color_rgb[2]-25), max(0, color_rgb[1]-25), max(0, color_rgb[0]-25), 240), -1)
    cv2.rectangle(cv_img, (400, 450), (540, 600),
                  (max(0, color_rgb[2]-40), max(0, color_rgb[1]-40), max(0, color_rgb[0]-40), 255), 2)

    return cv_img

def main():
    output_dir = 'app/assets/garments'
    os.makedirs(output_dir, exist_ok=True)

    garments = [
        # T-shirts
        ('tshirt', 'shirt_blue_01', (100, 170, 220), 'casual', 'Blue Casual T-Shirt'),
        ('tshirt', 'shirt_red_01', (200, 80, 80), 'casual', 'Red Casual T-Shirt'),
        ('tshirt', 'shirt_green_01', (80, 160, 100), 'fitted', 'Green Fitted T-Shirt'),

        # Formal shirts
        ('formal', 'shirt_white_01', (245, 245, 250), 'White Formal Shirt'),
        ('formal', 'shirt_blue_formal', (180, 200, 230), 'Light Blue Formal Shirt'),

        # Hoodies
        ('hoodie', 'hoodie_gray_01', (140, 140, 145), 'Gray Hoodie'),
        ('hoodie', 'hoodie_black_01', (50, 50, 55), 'Black Hoodie'),

        # Jackets
        ('jacket', 'jacket_black_01', (45, 45, 50), 'Black Leather Jacket'),
        ('jacket', 'jacket_brown_01', (120, 90, 70), 'Brown Jacket'),
    ]

    print("Creating realistic garment images...")
    print("=" * 60)

    for garment_data in garments:
        garment_type = garment_data[0]
        garment_id = garment_data[1]
        color = garment_data[2]

        print(f"\n Creating {garment_id}...")

        if garment_type == 'tshirt':
            style = garment_data[3]
            img = create_realistic_tshirt(color, garment_id, style)
        elif garment_type == 'formal':
            img = create_formal_shirt(color, garment_id)
        elif garment_type == 'hoodie':
            img = create_realistic_hoodie(color, garment_id)
        elif garment_type == 'jacket':
            img = create_realistic_jacket(color, garment_id)

        # Save
        output_path = f'{output_dir}/{garment_id}.png'
        cv2.imwrite(output_path, img)
        print(f"  ✓ Saved: {output_path}")

    print("\n" + "=" * 60)
    print("✅ All realistic garments created successfully!")
    print(f"\n📁 Location: {output_dir}/")
    print(f"📊 Total: {len(garments)} garments")

if __name__ == '__main__':
    main()
