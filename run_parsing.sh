#!/bin/bash
# Name of virtual environment
VENV_NAME="venv"
# Python script to run
PYTHON_SCRIPT="fcnt_log_parse.py"
# Create virtual environment if it doesn't exist
if [ ! -d "$VENV_NAME" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$VENV_NAME"
fi
# Activate virtual environment
echo "Activating virtual environment..."
source "$VENV_NAME/Scripts/activate"
# Upgrade pip (optional)
pip install --upgrade pip
# Install requirements if requirements.txt exists
if [ -f "requirements.txt" ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi
pip install colorama
pip install pandas
# Run Python script
echo "Running Python script..."
python "$PYTHON_SCRIPT"
# Deactivate virtual environment
deactivate
