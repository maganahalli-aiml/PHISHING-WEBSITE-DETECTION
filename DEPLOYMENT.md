# PhishGuard AI - Deployment Guide

This guide explains how to set up and deploy the PhishGuard AI phishing detection application.

## Prerequisites

- **Conda** (Miniconda or Anaconda) installed on your system
  - Download: https://docs.conda.io/en/latest/miniconda.html

## Quick Start

### 1. First-Time Setup

Run the setup script to create the conda environment with all dependencies:

```bash
./setup_environment.sh
```

This will:
- Create a conda environment named `xgb` with Python 3.10
- Install XGBoost with OpenMP support
- Install scikit-learn, pandas, numpy, and other ML libraries
- Install FastAPI, uvicorn, and web dependencies

### 2. Start the Server

Simply run:

```bash
./start_server.sh
```

The server will start at: **http://127.0.0.1:8001**

## Manual Setup (Alternative)

If you prefer to set up manually:

### Create Conda Environment

```bash
# Create environment
conda create -n xgb python=3.10 -y

# Install ML packages
conda install -n xgb xgboost scikit-learn pandas numpy joblib pyyaml -y

# Install web framework
conda run -n xgb pip install fastapi uvicorn jinja2 python-multipart
```

### Start Server Manually

```bash
conda run --no-capture-output -n xgb uvicorn api.main:app --host 127.0.0.1 --port 8001 --reload
```

Or activate the environment first:

```bash
conda activate xgb
uvicorn api.main:app --host 127.0.0.1 --port 8001 --reload
```

## Project Structure

```
PHISHING-WEBSITE-DETECTION/
├── api/
│   ├── main.py              # FastAPI application
│   └── templates/
│       └── index.html       # Web UI
├── inference/
│   └── predictor.py         # Model inference logic
├── src/
│   ├── config_loader.py     # Configuration loader
│   ├── data_loader.py       # Data loading utilities
│   ├── preprocessor.py      # Data preprocessing
│   ├── train_random_forest.py
│   ├── train_xgboost.py
│   ├── train_ann.py
│   └── pipeline.py          # Training pipeline
├── artifacts/
│   ├── scaler.pkl           # StandardScaler
│   ├── rf_model.pkl         # Random Forest model
│   ├── xgb_model.pkl        # XGBoost model
│   └── ann_mlp_model.pkl    # ANN model
├── notebook/
│   ├── EDA.ipynb           # Exploratory analysis
│   └── phising.csv         # Dataset
├── config.yaml              # Configuration file
├── run_pipeline.py          # Training entry point
├── setup_environment.sh     # Environment setup script
├── start_server.sh          # Server startup script
└── DEPLOYMENT.md           # This file
```

## Models Available

The application includes three trained models:

1. **Random Forest** (default)
   - Accuracy: 94.08%
   - Fast inference
   - No special dependencies

2. **XGBoost**
   - Accuracy: 97.06%
   - Best performance
   - Requires OpenMP (provided by conda)

3. **ANN (MLPClassifier)**
   - Accuracy: 96.16%
   - Neural network approach
   - Good balance of speed and accuracy

## Features

- **30 Phishing Detection Features**: URL structure, security indicators, domain trust metrics, page behavior
- **Model Selection**: Choose between Random Forest, XGBoost, or ANN
- **Confidence Scores**: See prediction confidence percentage
- **Quick Test Presets**: "Likely Legit" and "Likely Phishing" buttons for rapid testing
- **Error Handling**: User-friendly error messages
- **Auto-reload**: Development mode with automatic code reloading

## API Endpoints

### Web UI
- `GET /` - Interactive web interface

### API Endpoints
- `POST /predict` - Form-based prediction (used by UI)
- `POST /predict_json` - JSON API for programmatic access

### JSON API Example

```bash
curl -X POST "http://127.0.0.1:8001/predict_json" \
  -H "Content-Type: application/json" \
  -d '{
    "having_IP_Address": 1,
    "URL_Length": 0,
    "Shortining_Service": 1,
    "having_At_Symbol": 1,
    "double_slash_redirecting": 1,
    "Prefix_Suffix": -1,
    "having_Sub_Domain": -1,
    "SSLfinal_State": -1,
    "Domain_registeration_length": -1,
    "Favicon": 1,
    "port": 1,
    "HTTPS_token": -1,
    "Request_URL": 1,
    "URL_of_Anchor": -1,
    "Links_in_tags": 1,
    "SFH": -1,
    "Submitting_to_email": 1,
    "Abnormal_URL": -1,
    "Redirect": 0,
    "on_mouseover": 1,
    "RightClick": 1,
    "popUpWidnow": 1,
    "Iframe": 1,
    "age_of_domain": -1,
    "DNSRecord": -1,
    "web_traffic": -1,
    "Page_Rank": -1,
    "Google_Index": 1,
    "Links_pointing_to_page": 1,
    "Statistical_report": 1,
    "model_type": "xgboost"
  }'
```

## Troubleshooting

### XGBoost Not Loading

If XGBoost fails to load with OpenMP errors:
1. Make sure you're using the conda environment: `./start_server.sh`
2. Verify conda environment exists: `conda env list`
3. Recreate environment: `./setup_environment.sh`

### Port Already in Use

If port 8001 is already in use:
1. Kill existing process: `pkill -f "uvicorn api.main:app"`
2. Or use a different port: Edit `start_server.sh` and change `--port 8001`

### Models Not Found

If you see "model not found" errors:
1. Ensure `artifacts/` directory contains all `.pkl` files
2. Run training pipeline: `conda run -n xgb python run_pipeline.py`

## Retraining Models

To retrain the models with new data:

```bash
# Activate conda environment
conda activate xgb

# Run training pipeline
python run_pipeline.py
```

This will:
- Load data from `notebook/phising.csv`
- Train all three models
- Save updated models to `artifacts/`

## Production Deployment

For production deployment:

1. **Remove `--reload` flag** from `start_server.sh`
2. **Use production server**: Replace uvicorn with gunicorn + uvicorn workers
3. **Set host to `0.0.0.0`** to accept external connections
4. **Use environment variables** for configuration
5. **Add HTTPS/SSL** using nginx or similar reverse proxy
6. **Implement authentication** if needed
7. **Add logging and monitoring**

Example production command:
```bash
conda run -n xgb gunicorn api.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8001
```

## Support

For issues or questions:
1. Check terminal logs for error messages
2. Verify conda environment is active
3. Ensure all dependencies are installed
4. Check that model files exist in `artifacts/`
