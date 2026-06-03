$VENV_NAME = "venv"
$PYTHON_SCRIPT = "fcnt_log_parse.py"

if (-not (Test-Path $VENV_NAME)) {
    Write-Host "Creating virtual environment..."
    python -m venv $VENV_NAME
}

Write-Host "Activating virtual environment..."
& ".\$VENV_NAME\Scripts\Activate.ps1"

python -m pip install --upgrade pip

if (Test-Path "requirements.txt") {
    Write-Host "Installing dependencies..."
    pip install -r requirements.txt
}

pip install colorama
pip install pandas

Write-Host "Running Python script..."
python $PYTHON_SCRIPT