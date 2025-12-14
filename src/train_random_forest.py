import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from .utils import print_header

def train_random_forest(X_train, X_test, y_train, y_test, params, save_path):
    print_header("TRAINING RANDOM FOREST")

    # Map XGBoost params to RandomForest params
    rf_params = {
        'n_estimators': params.get('n_estimators', 400),
        'max_depth': params.get('max_depth', 7),
        'random_state': 42,
        'n_jobs': params.get('n_jobs', -1)
    }
    
    model = RandomForestClassifier(**rf_params)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    print("Accuracy:", accuracy_score(y_test, preds))
    print("Classification Report:\n", classification_report(y_test, preds))

    joblib.dump(model, save_path)
    print(f"Random Forest model saved → {save_path}")
