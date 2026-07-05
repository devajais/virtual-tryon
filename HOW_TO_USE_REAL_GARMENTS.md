# How to Use Real Garment Photos - Complete Tutorial

## 🎯 What You Need

1. Photos of real garments (t-shirts, jackets, etc.)
2. This AR Try-On application running
3. 5-10 minutes

---

## 📸 Step 1: Get Garment Photos

### Option A: Take Your Own Photos

**Setup:**
- Plain white or gray background
- Good lighting (natural daylight is best)
- Lay garment flat or hang it

**Take Photo:**
```
📱 Camera tips:
- Direct front view (not angled)
- Garment centered in frame
- Fill 60-80% of frame
- No shadows
- High resolution (>1000px)
```

**Example file:** `my_tshirt.jpg`

### Option B: Download Sample Garments

For testing, use free stock photos:
```bash
# Download a sample t-shirt image
curl -o sample_tshirt.jpg "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=1200"
```

---

## 🔧 Step 2: Remove Background

### Method 1: Using Our Tool (Recommended)

```bash
cd backend
source venv/bin/activate

# Process single image
python prepare_real_garment.py my_tshirt.jpg -o app/assets/garments/tshirt_custom.png

# That's it! Background removed and optimized.
```

**Expected output:**
```
Processing: my_tshirt.jpg
  Removing background (this may take a moment)...
  ✓ Saved: app/assets/garments/tshirt_custom.png
```

### Method 2: Using remove.bg (Online)

1. Go to **https://remove.bg**
2. Upload `my_tshirt.jpg`
3. Click "Remove Background"
4. Download HD version
5. Save as `backend/app/assets/garments/tshirt_custom.png`

### Method 3: Batch Process Multiple Garments

```bash
# Put all photos in a folder
mkdir garment_photos
cp *.jpg garment_photos/

# Process all at once
python prepare_real_garment.py garment_photos/ -b -o app/assets/garments/

# Files will be named: original_transparent.png
```

---

## 📝 Step 3: Add to Catalog

Edit `backend/app/routes/garments.py`:

```python
GARMENTS_CATALOG = [
    # ... existing garments ...

    # Add your new garment
    {
        "id": "tshirt_custom",              # Match filename (without .png)
        "name": "My Custom T-Shirt",        # Display name in UI
        "image_url": "/garments/tshirt_custom.png",  # Full filename
        "category": "shirt"                 # shirt, jacket, hoodie, or dress
    },
]
```

**Save the file.** The server will auto-reload.

---

## ✅ Step 4: Test It

1. **Check it's loaded:**
   ```bash
   curl http://localhost:8000/api/garments
   ```

   You should see your new garment in the JSON response.

2. **Open the app:**
   ```
   http://localhost:5173
   ```

3. **Try it on:**
   - Click "Start Try-On"
   - Upload a person photo (or use webcam)
   - Select your custom garment from the list
   - Click "Try On"
   - Wait 1-2 seconds
   - Compare with slider!

---

## 🎨 Complete Example: Adding a Red Hoodie

Let's add a real red hoodie step-by-step:

### 1. Get the photo
```bash
cd backend
# Example: download a sample hoodie image
curl -o red_hoodie_original.jpg "https://your-image-source.com/hoodie.jpg"
```

### 2. Remove background
```bash
source venv/bin/activate
python prepare_real_garment.py red_hoodie_original.jpg -o app/assets/garments/hoodie_red_custom.png
```

### 3. Add to catalog
Edit `app/routes/garments.py`:
```python
{
    "id": "hoodie_red_custom",
    "name": "Red Custom Hoodie",
    "image_url": "/garments/hoodie_red_custom.png",
    "category": "hoodie"
},
```

### 4. Verify
```bash
# Check file exists
ls app/assets/garments/hoodie_red_custom.png

# Check API returns it
curl http://localhost:8000/api/garments | grep "hoodie_red_custom"
```

### 5. Test in browser
- Open http://localhost:5173
- Should see "Red Custom Hoodie" in garment list
- Select it and try on!

---

## 🔍 Troubleshooting

### "Garment doesn't appear in list"

**Check:**
1. File exists: `ls backend/app/assets/garments/your_garment.png`
2. Added to catalog: `grep "your_garment" backend/app/routes/garments.py`
3. Server restarted: Check terminal for reload message
4. API returns it: `curl http://localhost:8000/api/garments`

### "Background removal failed"

**Try different method:**
```bash
# If grabcut fails
python prepare_real_garment.py input.jpg --method color

# Or use online tool: remove.bg
```

### "Garment looks too big/small"

**Adjust size multiplier:**

Edit `backend/app/services/advanced_overlay_service.py`, line ~80:

```python
# Make smaller: reduce these numbers
target_width = int(measurements['shoulder_width'] * 2.0)  # Was 2.5
target_height = int(measurements['torso_height'] * 1.4)   # Was 1.6

# Make bigger: increase these numbers
target_width = int(measurements['shoulder_width'] * 3.0)
target_height = int(measurements['torso_height'] * 1.8)
```

Restart server and test again.

### "Edges look rough"

**Optimize the image:**
```bash
python prepare_real_garment.py app/assets/garments/rough_garment.png --method optimize -o app/assets/garments/smooth_garment.png
```

### "Garment appears crooked"

**Cause:** Original photo was at an angle

**Fix:** Retake photo with garment perfectly straight, or:
```bash
# Edit in image editor to straighten, then process
```

---

## 📊 Best Practices

### ✅ Good Garment Photos

- **Resolution:** 1200x1600px or higher
- **Background:** Plain white, gray, or solid color
- **Lighting:** Even, no harsh shadows
- **Position:** Centered, fills 60-80% of frame
- **Orientation:** Front-facing, straight on
- **Quality:** Clear, in focus

### ❌ Avoid

- Person wearing the garment
- Busy or patterned backgrounds
- Extreme angles or side views
- Low resolution (<800px)
- Dark or poorly lit
- Wrinkled or bunched up

---

## 🚀 Quick Reference Commands

```bash
# Single garment
python prepare_real_garment.py input.jpg -o app/assets/garments/output.png

# Batch process
python prepare_real_garment.py input_folder/ -b -o app/assets/garments/

# Color-based removal (solid backgrounds)
python prepare_real_garment.py input.jpg --method color

# Optimize existing transparent image
python prepare_real_garment.py garment.png --method optimize

# Check garments loaded
curl http://localhost:8000/api/garments

# Restart backend
# (auto-reloads on file change, but if needed:)
# Ctrl+C to stop, then:
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

---

## 💡 Advanced: Adjust Fitting

For perfect fit, you can fine-tune the overlay algorithm:

### 1. Size Adjustment
File: `backend/app/services/advanced_overlay_service.py`

```python
# Line ~80: Change sizing
target_width = int(measurements['shoulder_width'] * 2.5)  # Adjust multiplier
target_height = int(measurements['torso_height'] * 1.6)   # Adjust multiplier
```

### 2. Position Adjustment
File: Same file, line ~200

```python
# Adjust anchor points for different garment styles
# For fitted garments: reduce offsets
# For loose garments: increase offsets
chest_offset = measurements['chest_width'] * 0.15  # Change 0.15
waist_offset = measurements['chest_width'] * 0.12  # Change 0.12
```

### 3. Warping Strength
File: Same file, line ~240

```python
# Control how much garment deforms to match body
influence = 100  # Increase = more deformation, Decrease = less
```

After changes, restart server and test.

---

## 📁 File Organization

Keep your garments organized:

```
backend/app/assets/garments/
├── shirts/
│   ├── casual/
│   │   ├── tshirt_blue.png
│   │   └── tshirt_red.png
│   └── formal/
│       ├── shirt_white.png
│       └── shirt_blue_formal.png
├── hoodies/
│   ├── hoodie_gray.png
│   └── hoodie_black.png
└── jackets/
    ├── jacket_leather.png
    └── jacket_denim.png
```

(Note: Update paths in catalog if you organize this way)

---

## 🎯 Summary Checklist

- [ ] Take/get garment photo
- [ ] Remove background with tool or online service
- [ ] Save to `backend/app/assets/garments/`
- [ ] Add entry to `garments.py` catalog
- [ ] Verify file exists
- [ ] Check API returns garment
- [ ] Test in browser
- [ ] Fine-tune if needed

---

## Next Steps

1. **Test with 2-3 garments first** to understand the process
2. **Batch process your inventory** once comfortable
3. **Fine-tune fitting parameters** for your specific use case
4. **Document your settings** for consistent results

**You're ready to add real garments!** 🎉
