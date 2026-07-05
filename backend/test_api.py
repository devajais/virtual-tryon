"""
Script to test API endpoints
Run backend server first: uvicorn main:app --reload
"""
import requests
import base64
import time

API_BASE = "http://localhost:8000/api"

def test_health():
    """Test health endpoint"""
    print("Testing health check...")
    response = requests.get("http://localhost:8000/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_garments():
    """Test garments endpoint"""
    print("Testing garments endpoint...")
    response = requests.get(f"{API_BASE}/garments")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Found {len(data)} garments:")
    for garment in data:
        print(f"  - {garment['name']} ({garment['id']})")
    print()
    return data

def test_detect_pose():
    """Test pose detection with test image"""
    print("Testing pose detection...")

    # Create a simple test image
    import cv2
    import numpy as np

    # Load or create test image
    try:
        img = cv2.imread('test_person.jpg')
        if img is None:
            print("  Creating simple test image...")
            img = np.ones((800, 600, 3), dtype=np.uint8) * 200
            cv2.putText(img, 'Test Image', (200, 400),
                       cv2.FONT_HERSHEY_SIMPLEX, 2, (100, 100, 100), 3)
    except:
        print("  Could not load test image, creating blank...")
        img = np.ones((800, 600, 3), dtype=np.uint8) * 200

    # Encode to base64
    _, buffer = cv2.imencode('.jpg', img)
    img_base64 = base64.b64encode(buffer).decode('utf-8')
    img_data_url = f"data:image/jpeg;base64,{img_base64}"

    # Send request
    start_time = time.time()
    response = requests.post(
        f"{API_BASE}/detect_pose",
        json={"image_data": img_data_url}
    )
    elapsed = time.time() - start_time

    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Success: {data['success']}")
        print(f"Processing time: {data['processing_time']:.3f}s")
        print(f"API call time: {elapsed:.3f}s")
        if data['success']:
            print(f"Confidence: {data['keypoints']['confidence']:.3f}")
    else:
        print(f"Error: {response.json()}")
    print()

def main():
    print("=" * 50)
    print("AR Try-On API Test Suite")
    print("=" * 50)
    print()

    try:
        test_health()
        garments = test_garments()
        test_detect_pose()

        print("=" * 50)
        print("✓ All tests completed")
        print("=" * 50)

    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to API")
        print("Make sure the backend server is running:")
        print("  cd backend")
        print("  source venv/bin/activate")
        print("  uvicorn main:app --reload")

if __name__ == '__main__':
    main()
