"""
Script to create a test person image for testing
Creates a simple figure with colored regions representing a person
"""
import cv2
import numpy as np

def create_test_person():
    """Create a simple test image representing a person"""
    # Create blank image
    img = np.ones((1200, 800, 3), dtype=np.uint8) * 240  # Light gray background

    # Skin tone color
    skin = (180, 170, 160)

    # Draw head
    cv2.circle(img, (400, 200), 80, skin, -1)

    # Draw neck
    cv2.rectangle(img, (370, 250), (430, 320), skin, -1)

    # Draw torso (light shirt)
    torso_pts = np.array([
        [250, 320],   # Left shoulder
        [550, 320],   # Right shoulder
        [520, 850],   # Right hip
        [280, 850],   # Left hip
    ], dtype=np.int32)
    cv2.fillPoly(img, [torso_pts], (200, 220, 240))

    # Draw arms
    # Left arm
    left_arm = np.array([
        [250, 320], [180, 380], [200, 650], [260, 620]
    ], dtype=np.int32)
    cv2.fillPoly(img, [left_arm], (200, 220, 240))

    # Right arm
    right_arm = np.array([
        [550, 320], [620, 380], [600, 650], [540, 620]
    ], dtype=np.int32)
    cv2.fillPoly(img, [right_arm], (200, 220, 240))

    # Draw hands
    cv2.circle(img, (200, 670), 35, skin, -1)
    cv2.circle(img, (600, 670), 35, skin, -1)

    # Draw legs (jeans)
    # Left leg
    cv2.rectangle(img, (280, 850), (390, 1150), (80, 100, 140), -1)
    # Right leg
    cv2.rectangle(img, (410, 850), (520, 1150), (80, 100, 140), -1)

    # Add some basic facial features
    # Eyes
    cv2.circle(img, (370, 190), 8, (50, 50, 50), -1)
    cv2.circle(img, (430, 190), 8, (50, 50, 50), -1)

    # Mouth
    cv2.ellipse(img, (400, 220), (20, 10), 0, 0, 180, (50, 50, 50), 2)

    # Add text
    cv2.putText(img, 'Test Person Image', (250, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (100, 100, 100), 2)

    return img

def main():
    print('Creating test person image...')
    img = create_test_person()

    # Save image
    output_path = 'test_person.jpg'
    cv2.imwrite(output_path, img)

    print(f'✓ Test image saved to: {output_path}')
    print('\nYou can use this image to test the try-on feature.')
    print('Note: For best results, use real photos of people.')

if __name__ == '__main__':
    main()
