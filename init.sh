#!/bin/bash
# HandwritingGenerator Initialization Script

echo "🚀 Initializing HandwritingGenerator..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if PyQt6 is installed
if ! python -c "import PyQt6" 2>/dev/null; then

    echo "Installing PyQt6..."
    pip install PyQt6
else
    echo "✅ PyQt6 is already installed"
fi

echo ""
echo "✅ Initialization complete!"
echo ""
echo "To run the application:"
echo "  python main.py"
echo ""
echo "To activate the virtual environment manually:"
echo "  source venv/bin/activate"