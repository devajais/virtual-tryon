#!/bin/bash

# Installation Verification Script
# Run this after initial setup to verify everything is configured correctly

echo "🔍 AR Try-On Installation Verification"
echo "========================================"
echo ""

ERRORS=0

# Check Python version
echo "1. Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "   ✓ $PYTHON_VERSION"
else
    echo "   ❌ Python 3 not found"
    ERRORS=$((ERRORS + 1))
fi
echo ""

# Check Node version
echo "2. Checking Node.js installation..."
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    echo "   ✓ Node $NODE_VERSION"
else
    echo "   ❌ Node.js not found"
    ERRORS=$((ERRORS + 1))
fi
echo ""

# Check npm version
echo "3. Checking npm installation..."
if command -v npm &> /dev/null; then
    NPM_VERSION=$(npm --version)
    echo "   ✓ npm $NPM_VERSION"
else
    echo "   ❌ npm not found"
    ERRORS=$((ERRORS + 1))
fi
echo ""

# Check backend venv
echo "4. Checking backend virtual environment..."
if [ -d "backend/venv" ]; then
    echo "   ✓ Virtual environment exists"

    # Check if dependencies are installed
    if [ -f "backend/venv/lib/python*/site-packages/fastapi/__init__.py" ] 2>/dev/null; then
        echo "   ✓ FastAPI installed"
    else
        echo "   ⚠️  FastAPI not found in venv"
        echo "      Run: cd backend && source venv/bin/activate && pip install -r requirements.txt"
        ERRORS=$((ERRORS + 1))
    fi
else
    echo "   ❌ Virtual environment not found"
    echo "      Run: cd backend && python3 -m venv venv"
    ERRORS=$((ERRORS + 1))
fi
echo ""

# Check frontend node_modules
echo "5. Checking frontend dependencies..."
if [ -d "frontend/node_modules" ]; then
    echo "   ✓ node_modules exists"

    if [ -d "frontend/node_modules/react" ]; then
        echo "   ✓ React installed"
    else
        echo "   ⚠️  React not found in node_modules"
        echo "      Run: cd frontend && npm install"
        ERRORS=$((ERRORS + 1))
    fi
else
    echo "   ❌ node_modules not found"
    echo "      Run: cd frontend && npm install"
    ERRORS=$((ERRORS + 1))
fi
echo ""

# Check project structure
echo "6. Checking project structure..."
REQUIRED_DIRS=(
    "backend/app/models"
    "backend/app/routes"
    "backend/app/services"
    "backend/app/utils"
    "frontend/src/components"
    "frontend/src/pages"
    "frontend/src/services"
    "frontend/src/types"
)

for dir in "${REQUIRED_DIRS[@]}"; do
    if [ -d "$dir" ]; then
        echo "   ✓ $dir"
    else
        echo "   ❌ Missing: $dir"
        ERRORS=$((ERRORS + 1))
    fi
done
echo ""

# Check for sample garments
echo "7. Checking sample garments..."
mkdir -p backend/app/assets/garments
GARMENT_FILES=(
    "backend/app/assets/garments/shirt_blue_01.png"
    "backend/app/assets/garments/shirt_white_01.png"
    "backend/app/assets/garments/jacket_black_01.png"
    "backend/app/assets/garments/hoodie_gray_01.png"
)

GARMENTS_MISSING=0
for file in "${GARMENT_FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "   ✓ $(basename $file)"
    else
        echo "   ⚠️  Missing: $(basename $file)"
        GARMENTS_MISSING=$((GARMENTS_MISSING + 1))
    fi
done

if [ $GARMENTS_MISSING -gt 0 ]; then
    echo ""
    echo "   To create sample garments:"
    echo "   cd backend && source venv/bin/activate && python create_sample_garments.py"
fi
echo ""

# Check ports availability
echo "8. Checking port availability..."
if lsof -Pi :8000 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "   ⚠️  Port 8000 is already in use"
    echo "      Run: lsof -ti:8000 | xargs kill -9"
else
    echo "   ✓ Port 8000 available"
fi

if lsof -Pi :5173 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "   ⚠️  Port 5173 is already in use"
    echo "      Run: lsof -ti:5173 | xargs kill -9"
else
    echo "   ✓ Port 5173 available"
fi
echo ""

# Summary
echo "========================================"
if [ $ERRORS -eq 0 ]; then
    echo "✅ Installation verification PASSED"
    echo ""
    echo "Next steps:"
    echo "1. Generate sample garments (if not done):"
    echo "   cd backend && source venv/bin/activate && python create_sample_garments.py"
    echo ""
    echo "2. Start the application:"
    echo "   ./start.sh"
    echo ""
    echo "3. Open browser to: http://localhost:5173"
else
    echo "⚠️  Found $ERRORS issue(s)"
    echo ""
    echo "Please fix the issues above and run this script again."
fi
echo "========================================"
