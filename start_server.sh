#!/bin/bash

# PhishGuard AI - Server Startup Script
# This script initializes the conda environment with XGBoost and starts the FastAPI server

set -e  # Exit on error

echo "🛡️  Starting PhishGuard AI Server..."
echo "=================================="

# Check if conda is available
if ! command -v conda &> /dev/null; then
    echo "❌ Error: conda is not installed or not in PATH"
    echo "Please install Miniconda or Anaconda first"
    exit 1
fi

# Check if xgb environment exists
if ! conda env list | grep -q "^xgb "; then
    echo "❌ Error: conda environment 'xgb' not found"
    echo "Please create it first with:"
    echo "  conda create -n xgb python=3.10 xgboost scikit-learn pandas numpy joblib -y"
    exit 1
fi

# Check if FastAPI is installed in xgb environment
if ! conda run -n xgb python -c "import fastapi" 2>/dev/null; then
    echo "📦 Installing web dependencies in xgb environment..."
    conda run -n xgb pip install fastapi uvicorn jinja2 python-multipart pyyaml
fi

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
cd "$SCRIPT_DIR"

echo ""
echo "✅ Environment: conda xgb"
echo "✅ Models: Random Forest, XGBoost, ANN"
echo "✅ Port: 8001"
echo ""
echo "Starting server..."
echo "=================================="
echo ""

# Start the FastAPI server using conda environment
conda run --no-capture-output -n xgb uvicorn api.main:app --host 127.0.0.1 --port 8001 --reload
