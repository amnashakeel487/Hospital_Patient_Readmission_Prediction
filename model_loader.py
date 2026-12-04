import joblib
from pathlib import Path


# Locate the project directory
BASE_DIR = Path(__file__).resolve().parent

# Locate the saved model
MODEL_PATH = BASE_DIR / "readmission_model_bundle.joblib"


def load_model_bundle():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model file not found: {MODEL_PATH}"
        )

    # Load the complete trained model bundle
    model_bundle = joblib.load(MODEL_PATH)

    return model_bundle