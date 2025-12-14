#!/bin/bash

# PhishGuard AI - Environment Setup Script
# This script creates and configures the conda environment with all dependencies

set -e  # Exit on error

echo "🛡️  PhishGuard AI - Environment Setup"
echo "====================================="

# Check if conda is available
if ! command -v conda &> /dev/null; then
    echo "❌ Error: conda is not installed or not in PATH"
    echo ""
    echo "Please install Miniconda from:"
    echo "  https://docs.conda.io/en/latest/miniconda.html"
    echo ""
    echo "Or install Anaconda from:"
    echo "  https://www.anaconda.com/products/distribution"
    exit 1
fi

echo ""
echo "Step 1: Creating conda environment 'xgb'..."
echo "-------------------------------------------"

# Check if xgb environment already exists
if conda env list | grep -q "^xgb "; then
    echo "⚠️  Environment 'xgb' already exists"
    read -p "Do you want to remove and recreate it? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Removing existing environment..."
        conda env remove -n xgb -y
    else
        echo "Skipping environment creation"
        ENV_EXISTS=true
    fi
fi

if [ "$ENV_EXISTS" != "true" ]; then
    echo "Creating new conda environment with Python 3.10..."
    conda create -n xgb python=3.10 -y
fi

echo ""
echo "Step 2: Installing ML packages..."
echo "----------------------------------"
conda install -n xgb xgboost scikit-learn pandas numpy joblib pyyaml -y

echo ""
echo "Step 3: Installing web framework packages..."
echo "----------------------------------------------"
conda run -n xgb pip install fastapi uvicorn jinja2 python-multipart

echo ""
echo "✅ Setup Complete!"
echo "=================="
echo ""
echo "Environment 'xgb' is ready with:"
echo "  • Python 3.10"
echo "  • XGBoost (with OpenMP support)"
echo "  • scikit-learn"
echo "  • pandas, numpy, joblib"
echo "  • FastAPI, uvicorn"
echo ""
echo "To start the server, run:"
echo "  ./start_server.sh"
echo ""
echo "Or manually activate the environment:"
echo "  conda activate xgb"
echo "  uvicorn api.main:app --host 127.0.0.1 --port 8001 --reload"
