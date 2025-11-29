#!/bin/bash

# Spotify Clone Application Launcher

echo "========================================"
echo "   Spotify Clone Application"
echo "========================================"
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null
then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3.6 or higher."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $PYTHON_VERSION"
echo ""

# Check if Pillow is installed
if ! python3 -c "import PIL" &> /dev/null
then
    echo "Warning: Pillow (PIL) is not installed."
    echo "Installing Pillow..."
    pip3 install pillow
    echo ""
fi

echo "Starting Spotify Clone..."
echo ""
echo "Demo Credentials:"
echo "  Username: demo"
echo "  Password: demo123"
echo ""
echo "========================================"
echo ""

# Run the application
python3 spotify_app.py
