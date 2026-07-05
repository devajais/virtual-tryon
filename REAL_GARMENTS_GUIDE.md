# Complete Guide: Using Real Garment Photos

This guide explains how to prepare and use **real clothing photos** for accurate AR try-on.

---

## Quick Start

### Option 1: Use Online Background Removal (Easiest)

1. Take/find a photo of your garment on a plain background
2. Go to **remove.bg** or **photoscissors.com**
3. Upload photo, download transparent PNG
4. Save to `backend/app/assets/garments/your_garment.png`
5. Add to catalog in `backend/app/routes/garments.py`

### Option 2: Use Our Tool (Best Quality)

```bash
cd backend
source venv/bin/activate
python prepare_real_garment.py path/to/your_garment.jpg
```

---

## Step-by-Step: Preparing Real Garments

### Step 1: Capture Good Photos

**Best practices:**
- Use a **plain background** (white, gray, or solid color)
- **Flat lay** the garment on a surface, or hang it
- **Good lighting** - avoid harsh shadows
- **Front-facing** view (not at an angle)
- **High resolution** (at least 1000px wide)
- Garment should be **centered** in frame
- **Smoothed out** - no major wrinkles

**Examples of good photos:**
```
✅ T-shirt laid flat on white background
✅ Jacket hung on white wall
✅ Shirt on mannequin (solid background)
```

**Avoid:**
```
❌ Garment on patterned background
❌ Person wearing the garment
❌ Cluttered or messy background
❌ Dark, poorly lit photos
❌ Extreme angles or perspective
```

### Step 2: Remove Background

#### Method A: Automatic (GrabCut)

```bash
cd backend
source venv/bin/activate

# Single image
python prepare_real_garment.py input/tshirt.jpg -o app/assets/garments/tshirt_blue.png

# Batch process folder
python prepare_real_garment.py input_folder/ -b -o app/assets/garments/
```

**Best for:** Most garments, especially with solid backgrounds

#### Method B: Color-Based

```bash
python prepare_real_garment.py input/tshirt.jpg --method color
```

**Best for:** Garments on solid white/green backgrounds

#### Method C: Online Tools

1. **Remove.bg**
   - Go to https://remove.bg
   - Upload image
   - Download HD version (free with account)

2. **PhotoScissors**
   - Go to https://photoscissors.com
   - Upload image
   - Download result

3. **Photoshop/GIMP**
   - Use magic wand or quick selection
   - Delete background
   - Export as PNG with transparency

### Step 3: Optimize the Result

After background removal, optimize the image:

```bash
python prepare_real_garment.py garment_transparent.png --method optimize
```

This will:
- Resize to optimal dimensions (~1600px height)
- Clean up edges
- Smooth alpha channel
- Remove artifacts

### Step 4: Add to Catalog

Edit `backend/app/routes/garments.py`:

```python
GARMENTS_CATALOG = [
    {
        "id": "my_tshirt_red",      # Unique ID
        "name": "Red Cotton T-Shirt",  # Display name
        "image_url": "/garments/my_tshirt_red.png",  # File name
        "category": "shirt"         # Category
    },
    # Add more...
]
```

### Step 5: Test

1. Restart backend server (or it auto-reloads)
2. Go to http://localhost:5173
3. Upload a person photo
4. Select your garment
5. Click "Try On"

---

## Advanced: Batch Processing

Process multiple garments at once:

```bash
# 1. Put all garment photos in a folder
mkdir garment_photos
# Copy your JPG/PNG files into garment_photos/

# 2. Process all at once
python prepare_real_garment.py garment_photos/ -b -o app/assets/garments/

# 3. Rename files appropriately
cd app/assets/garments
mv garment1_transparent.png tshirt_blue.png
mv garment2_transparent.png hoodie_gray.png
# etc.
```

---

## Garment Photo Specifications

### Optimal Specifications

| Property | Recommended | Minimum |
|----------|-------------|---------|
| **Format** | PNG with alpha | PNG |
| **Width** | 1000-1500px | 800px |
| **Height** | 1400-1800px | 1000px |
| **Aspect Ratio** | ~3:4 or 2:3 | Any |
| **Background** | Transparent | Transparent |
| **File Size** | 1-5 MB | <10 MB |

### Garment Positioning in Image

For best results, garment should occupy:
- **Width**: 60-80% of image width
- **Height**: 70-90% of image height
- **Centered**: Horizontally and vertically
- **Orientation**: Front-facing, straight on

---

## Troubleshooting

### Problem: Background not removed cleanly

**Solution:**
```bash
# Try adjusting GrabCut iterations (5 is default)
# Edit prepare_real_garment.py line 28:
cv2.grabCut(img, mask, rect, bgd_model, fgd_model, 10, cv2.GC_INIT_WITH_RECT)
# Increase 5 → 10 for better quality

# Or use color method if background is solid
python prepare_real_garment.py input.jpg --method color
```

### Problem: Garment edges look rough

**Solution:**
```bash
# After background removal, use optimize
python prepare_real_garment.py garment.png --method optimize -o garment_smooth.png
```

### Problem: Garment doesn't fit well on person

**Causes:**
1. Garment photo has wrong orientation (not front-facing)
2. Garment is at an angle in the photo
3. Person photo has unusual pose

**Solutions:**
- Re-capture garment photo flat and straight
- Use person photo with arms down, front-facing
- Adjust overlay settings in `advanced_overlay_service.py`

### Problem: Garment appears too big/small

**Solution:**
Edit `backend/app/services/advanced_overlay_service.py`:

```python
# Line ~80: Adjust sizing multiplier
target_width = int(measurements['shoulder_width'] * 2.5)  # Change 2.5
target_height = int(measurements['torso_height'] * 1.6)   # Change 1.6
```

Lower numbers = smaller garment
Higher numbers = larger garment

---

## Where to Find Real Garment Photos

### Free Sources

1. **Your Own Photos**
   - Take photos of your actual inventory
   - Best for retail/showroom use

2. **E-commerce Sites** (with permission)
   - Many clothing sites have product photos
   - **Important:** Only use with proper licensing/permission

3. **Stock Photo Sites**
   - Unsplash: https://unsplash.com/s/photos/clothing
   - Pexels: https://pexels.com/search/clothes/
   - Check license before use

4. **Create Mock-ups**
   - Use Photoshop to create flat garments
   - Export with transparent background

### Commercial Sources

1. **PlaceIt by Envato**
   - Generate mockups with transparent backgrounds

2. **Printful / Printify**
   - Free mockup generators

3. **Adobe Stock**
   - High-quality garment images

---

## Sample Dataset

We've included some sample garments. To test with better quality:

```bash
cd backend
source venv/bin/activate

# Generate improved sample garments
python create_realistic_garments.py
```

This creates 9 realistic garments:
- 3 T-shirts (casual, fitted styles)
- 2 Formal shirts
- 2 Hoodies
- 2 Jackets

---

## API: Adding Garments Programmatically

You can also add garments via API (future feature):

```python
# Example API endpoint to add
POST /api/garments/upload
Content-Type: multipart/form-data

{
  "name": "Red T-Shirt",
  "category": "shirt",
  "image": <file>
}
```

---

## Performance Tips

### Large Garment Files

If garments are >5MB:

```bash
# Compress PNG
pngquant garment.png --output garment_compressed.png
# Or
convert garment.png -quality 95 garment_optimized.png
```

### Many Garments

For 50+ garments:
- Use CDN for garment images
- Implement lazy loading
- Cache processed results
- Use image sprites for previews

---

## Best Practices Summary

✅ **DO:**
- Use high-resolution photos
- Plain, solid backgrounds
- Front-facing orientation
- Good, even lighting
- Save as PNG with alpha channel
- Test each garment after adding

❌ **DON'T:**
- Use low-quality images
- Include complex backgrounds
- Use photos with people wearing garments
- Use extreme angles or perspectives
- Forget to restart server after adding

---

## Next Steps

1. **Capture/find** 3-5 garment photos
2. **Remove backgrounds** using tool or online service
3. **Save** to `backend/app/assets/garments/`
4. **Add to catalog** in `garments.py`
5. **Test** with various person photos
6. **Fine-tune** overlay settings if needed

---

## Need Help?

**Common issues:**
- Background removal not clean → Try different method or manual editing
- Garment too big/small → Adjust size multipliers
- Edges look bad → Use optimize method
- Wrong position → Check garment orientation in photo

**For support:**
- Check `SETUP.md` for installation issues
- See `ARCHITECTURE.md` for technical details
- Review `prepare_real_garment.py` code for customization
