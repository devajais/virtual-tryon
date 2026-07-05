"""
Tool to prepare real garment photos for AR try-on
- Removes background
- Creates transparency
- Optimizes for overlay
"""
import cv2
import numpy as np
from PIL import Image
import argparse
import os

def remove_background_grabcut(image_path, output_path):
    """
    Remove background using GrabCut algorithm
    Works well for garments on solid backgrounds
    """
    print(f"Processing: {image_path}")

    # Load image
    img = cv2.imread(image_path)
    if img is None:
        print("❌ Error: Could not load image")
        return False

    h, w = img.shape[:2]

    # Create mask
    mask = np.zeros(img.shape[:2], np.uint8)

    # Temporary arrays for GrabCut
    bgd_model = np.zeros((1, 65), np.float64)
    fgd_model = np.zeros((1, 65), np.float64)

    # Define rectangle around garment (assuming centered)
    # Adjust margins based on your images
    margin_x = int(w * 0.05)  # 5% margin
    margin_y = int(h * 0.05)
    rect = (margin_x, margin_y, w - 2 * margin_x, h - 2 * margin_y)

    print("  Removing background (this may take a moment)...")

    # Apply GrabCut
    cv2.grabCut(img, mask, rect, bgd_model, fgd_model, 5, cv2.GC_INIT_WITH_RECT)

    # Modify mask: 0 and 2 are background, 1 and 3 are foreground
    mask2 = np.where((mask == 2) | (mask == 0), 0, 1).astype('uint8')

    # Apply mask
    img_rgba = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    img_rgba[:, :, 3] = mask2 * 255

    # Refine edges with morphology
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    alpha = img_rgba[:, :, 3]
    alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, kernel)
    alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
    img_rgba[:, :, 3] = alpha

    # Save result
    cv2.imwrite(output_path, img_rgba)
    print(f"  ✓ Saved: {output_path}")

    return True

def remove_background_color(image_path, output_path, bg_color=None):
    """
    Remove background by color similarity
    Good for solid color backgrounds (white, green screen, etc.)
    """
    print(f"Processing: {image_path}")

    img = cv2.imread(image_path)
    if img is None:
        print("❌ Error: Could not load image")
        return False

    # Convert to RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # If no background color specified, use corners to guess
    if bg_color is None:
        # Sample corners to estimate background color
        h, w = img_rgb.shape[:2]
        corners = [
            img_rgb[0, 0],
            img_rgb[0, w-1],
            img_rgb[h-1, 0],
            img_rgb[h-1, w-1]
        ]
        bg_color = np.mean(corners, axis=0).astype(int)
        print(f"  Detected background color: {bg_color}")

    # Create mask based on color similarity
    lower = np.array([max(0, c - 40) for c in bg_color])
    upper = np.array([min(255, c + 40) for c in bg_color])

    mask = cv2.inRange(img_rgb, lower, upper)
    mask_inv = cv2.bitwise_not(mask)

    # Refine mask
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    mask_inv = cv2.morphologyEx(mask_inv, cv2.MORPH_CLOSE, kernel)
    mask_inv = cv2.morphologyEx(mask_inv, cv2.MORPH_OPEN, kernel)

    # Smooth edges
    mask_inv = cv2.GaussianBlur(mask_inv, (5, 5), 0)

    # Create RGBA image
    img_rgba = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    img_rgba[:, :, 3] = mask_inv

    # Save
    cv2.imwrite(output_path, img_rgba)
    print(f"  ✓ Saved: {output_path}")

    return True

def optimize_garment(image_path, output_path, target_height=1600):
    """
    Optimize existing transparent garment image
    - Resize to optimal dimensions
    - Clean up edges
    - Ensure proper format
    """
    print(f"Optimizing: {image_path}")

    img = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
    if img is None:
        print("❌ Error: Could not load image")
        return False

    # Ensure BGRA format
    if img.shape[2] == 3:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
        img[:, :, 3] = 255  # Full opacity

    # Resize maintaining aspect ratio
    h, w = img.shape[:2]
    if h > target_height:
        aspect = w / h
        new_h = target_height
        new_w = int(target_height * aspect)
        img = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
        print(f"  Resized: {w}x{h} → {new_w}x{new_h}")

    # Clean alpha channel
    alpha = img[:, :, 3]

    # Remove small artifacts
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    alpha = cv2.morphologyEx(alpha, cv2.MORPH_OPEN, kernel)

    # Smooth edges
    alpha = cv2.GaussianBlur(alpha, (3, 3), 0)

    img[:, :, 3] = alpha

    # Save
    cv2.imwrite(output_path, img)
    print(f"  ✓ Saved: {output_path}")

    return True

def batch_process(input_dir, output_dir, method='grabcut'):
    """Process multiple garment images"""
    os.makedirs(output_dir, exist_ok=True)

    image_files = [f for f in os.listdir(input_dir)
                   if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]

    print(f"\n📁 Found {len(image_files)} images in {input_dir}")
    print("=" * 60)

    for img_file in image_files:
        input_path = os.path.join(input_dir, img_file)
        output_name = os.path.splitext(img_file)[0] + '_transparent.png'
        output_path = os.path.join(output_dir, output_name)

        print(f"\n[{image_files.index(img_file) + 1}/{len(image_files)}]")

        if method == 'grabcut':
            remove_background_grabcut(input_path, output_path)
        elif method == 'color':
            remove_background_color(input_path, output_path)

    print("\n" + "=" * 60)
    print(f"✅ Processed {len(image_files)} images")
    print(f"📁 Output: {output_dir}/")

def main():
    parser = argparse.ArgumentParser(
        description='Prepare real garment photos for AR try-on'
    )
    parser.add_argument('input', help='Input image path or directory')
    parser.add_argument('-o', '--output', help='Output path or directory')
    parser.add_argument('-m', '--method', choices=['grabcut', 'color', 'optimize'],
                        default='grabcut', help='Background removal method')
    parser.add_argument('-b', '--batch', action='store_true',
                        help='Process directory of images')

    args = parser.parse_args()

    if args.batch:
        output_dir = args.output or 'processed_garments'
        batch_process(args.input, output_dir, args.method)
    else:
        if not args.output:
            base = os.path.splitext(args.input)[0]
            args.output = f"{base}_transparent.png"

        if args.method == 'grabcut':
            remove_background_grabcut(args.input, args.output)
        elif args.method == 'color':
            remove_background_color(args.input, args.output)
        elif args.method == 'optimize':
            optimize_garment(args.input, args.output)

if __name__ == '__main__':
    # If run without args, show instructions
    import sys
    if len(sys.argv) == 1:
        print("=" * 70)
        print("  GARMENT PHOTO PREPARATION TOOL")
        print("=" * 70)
        print("\nThis tool removes backgrounds from real garment photos")
        print("\nUsage:")
        print("  Single image:")
        print("    python prepare_real_garment.py path/to/garment.jpg")
        print("\n  Batch processing:")
        print("    python prepare_real_garment.py input_folder/ -b -o output_folder/")
        print("\n  Methods:")
        print("    --method grabcut  : AI-based removal (best quality, slower)")
        print("    --method color    : Color-based removal (good for solid backgrounds)")
        print("    --method optimize : Just optimize existing transparent image")
        print("\nExample:")
        print("  python prepare_real_garment.py my_tshirt.jpg -o app/assets/garments/tshirt_red.png")
        print("\n" + "=" * 70)
    else:
        main()
