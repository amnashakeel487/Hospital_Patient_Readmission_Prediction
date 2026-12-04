import joblib
from pathlib import Path

# Get the project folder location
BASE_DIR = Path(__file__).resolve().parent

# Get the saved model file
MODEL_PATH = BASE_DIR / "readmission_model_bundle.joblib"

# Check whether the file exists
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}"
    )

# Load the saved model bundle
model_bundle = joblib.load(MODEL_PATH)

# Extract the three trained components
preprocessor = model_bundle["preprocessor"]
feature_selector = model_bundle["feature_selector"]
model = model_bundle["model"]

# Display verification results
print("Model bundle loaded successfully!")

print("Model:", model_bundle["model_name"])
print("Preprocessor:", type(preprocessor).__name__)
print("Feature Selector:", type(feature_selector).__name__)
print("ML Model:", type(model).__name__)

print(
    "Selected Features:",
    feature_selector.get_support().sum()
)

print("All model components loaded successfully!")