from .config_loader import load_config
from .data_loader import load_dataset
from .preprocessor import preprocess_data
from .train_ann import train_ann 
from .train_random_forest import train_random_forest
from .train_xgboost import train_xgboost

class Pipeline:
    def __init__(self):
        self.config = load_config()
    
    def run(self):
        df = load_dataset(self.config["data"]["file_path"])

        X_train, X_test, y_train, y_test = preprocess_data(
            df=df,
            target_col=self.config["data"]["target_column"],
            test_size=self.config["data"]["test_size"],
            random_state=self.config["data"]["random_state"],
            scaler_path=f"{self.config['artifacts']['directory']}/{self.config['artifacts']['scaler_filename']}"
        )

        # Train Random Forest
        train_random_forest(
            X_train, X_test, y_train, y_test,
            params=self.config["random_forest"],
            save_path=f"{self.config['artifacts']['directory']}/{self.config['artifacts']['rf_model_filename']}"
        )

        # Train XGBoost
        train_xgboost(
            X_train, X_test, y_train, y_test,
            params=self.config["xgboost"],
            save_path=f"{self.config['artifacts']['directory']}/{self.config['artifacts']['xgb_model_filename']}"
        )

        # Train ANN
        train_ann(
            X_train, X_test, y_train, y_test,
            params=self.config["mlp"],
            save_path=f"{self.config['artifacts']['directory']}/{self.config['artifacts']['ann_model_filename']}"
        )

        print("\n✅ Pipeline Completed Successfully!")
