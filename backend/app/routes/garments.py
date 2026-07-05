"""Garment catalog endpoints"""
from fastapi import APIRouter
from typing import List
from app.models.garment import Garment

router = APIRouter()

# Sample garment catalog
GARMENTS_CATALOG = [
    # Casual T-Shirts
    {
        "id": "shirt_blue_01",
        "name": "Blue Casual T-Shirt",
        "image_url": "/garments/shirt_blue_01.png",
        "category": "shirt"
    },
    {
        "id": "shirt_red_01",
        "name": "Red Casual T-Shirt",
        "image_url": "/garments/shirt_red_01.png",
        "category": "shirt"
    },
    {
        "id": "shirt_green_01",
        "name": "Green Fitted T-Shirt",
        "image_url": "/garments/shirt_green_01.png",
        "category": "shirt"
    },

    # Formal Shirts
    {
        "id": "shirt_white_01",
        "name": "White Formal Shirt",
        "image_url": "/garments/shirt_white_01.png",
        "category": "shirt"
    },
    {
        "id": "shirt_blue_formal",
        "name": "Light Blue Formal Shirt",
        "image_url": "/garments/shirt_blue_formal.png",
        "category": "shirt"
    },

    # Hoodies
    {
        "id": "hoodie_gray_01",
        "name": "Gray Hoodie",
        "image_url": "/garments/hoodie_gray_01.png",
        "category": "hoodie"
    },
    {
        "id": "hoodie_black_01",
        "name": "Black Hoodie",
        "image_url": "/garments/hoodie_black_01.png",
        "category": "hoodie"
    },

    # Jackets
    {
        "id": "jacket_black_01",
        "name": "Black Leather Jacket",
        "image_url": "/garments/jacket_black_01.png",
        "category": "jacket"
    },
    {
        "id": "jacket_brown_01",
        "name": "Brown Jacket",
        "image_url": "/garments/jacket_brown_01.png",
        "category": "jacket"
    }
]

@router.get("/garments", response_model=List[Garment])
async def get_garments(category: str = None):
    """
    Get available garments catalog

    Args:
        category: Optional filter by category (shirt, jacket, hoodie, dress)

    Returns:
        List of available garments
    """
    if category:
        return [g for g in GARMENTS_CATALOG if g["category"] == category]
    return GARMENTS_CATALOG

@router.get("/garments/{garment_id}", response_model=Garment)
async def get_garment(garment_id: str):
    """Get specific garment by ID"""
    garment = next((g for g in GARMENTS_CATALOG if g["id"] == garment_id), None)
    if not garment:
        return {"error": "Garment not found"}
    return garment
