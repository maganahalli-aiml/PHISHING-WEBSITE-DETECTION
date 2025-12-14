import warnings
warnings.filterwarnings('ignore', category=UserWarning)

import joblib
import numpy as np
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
ARTIFACTS_DIR = BASE_DIR / "artifacts"

# Load scaler and models (lazy load XGBoost to avoid OpenMP issues)
scaler = joblib.load(ARTIFACTS_DIR / "scaler.pkl")
rf_model = joblib.load(ARTIFACTS_DIR / "rf_model.pkl")
ann_model = joblib.load(ARTIFACTS_DIR / "ann_mlp_model.pkl")

# XGBoost model loaded on demand
_xgb_model = None

def _get_xgb_model():
    global _xgb_model
    if _xgb_model is None:
        try:
            _xgb_model = joblib.load(ARTIFACTS_DIR / "xgb_model.pkl")
        except Exception as e:
            raise RuntimeError(f"XGBoost model could not be loaded. Try using 'random_forest' or 'ann' instead. Error: {e}")
    return _xgb_model

# Feature list (must match training order)
FEATURES = [
    "having_IP_Address",
    "URL_Length",
    "Shortining_Service",
    "having_At_Symbol",
    "double_slash_redirecting",
    "Prefix_Suffix",
    "having_Sub_Domain",
    "SSLfinal_State",
    "Domain_registeration_length",
    "Favicon",
    "port",
    "HTTPS_token",
    "Request_URL",
    "URL_of_Anchor",
    "Links_in_tags",
    "SFH",
    "Submitting_to_email",
    "Abnormal_URL",
    "Redirect",
    "on_mouseover",
    "RightClick",
    "popUpWidnow",
    "Iframe",
    "age_of_domain",
    "DNSRecord",
    "web_traffic",
    "Page_Rank",
    "Google_Index",
    "Links_pointing_to_page",
    "Statistical_report",
]


def predict(input_data: dict, model_type: str = "xgboost"):
    """
    Make prediction using the specified model.
    
    Args:
        input_data: Dictionary with feature names as keys and values (1, 0, -1)
        model_type: One of "xgboost", "random_forest", or "ann"
    
    Returns:
        Dictionary with prediction result and confidence
    """
    # Convert input dict to DataFrame with feature names
    feature_data = {f: [input_data.get(f, -1)] for f in FEATURES}
    feature_df = pd.DataFrame(feature_data)
    
    # Scale features
    scaled_features = scaler.transform(feature_df)
    
    # Select model
    if model_type == "random_forest":
        model = rf_model
    elif model_type == "xgboost":
        model = _get_xgb_model()
    elif model_type == "ann":
        model = ann_model
    else:
        raise ValueError(f"Unknown model type: {model_type}")
    
    # Make prediction
    prediction = model.predict(scaled_features)[0]
    
    # Get probability if available
    try:
        probabilities = model.predict_proba(scaled_features)[0]
        confidence = float(max(probabilities))
    except:
        confidence = None
    
    # Interpret result
    result_label = "Legitimate" if prediction == 1 else "Phishing"
    
    return {
        "prediction": int(prediction),
        "label": result_label,
        "result_text": result_label,
        "confidence": confidence,
        "model": model_type.replace("_", " ").title(),
        "model_used": model_type
    }
