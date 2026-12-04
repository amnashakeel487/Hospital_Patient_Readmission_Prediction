import joblib
import pandas as pd
from pathlib import Path

# Load the trained model bundle
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "readmission_model_bundle.joblib"

model_bundle = joblib.load(MODEL_PATH)

preprocessor = model_bundle["preprocessor"]
feature_selector = model_bundle["feature_selector"]
model = model_bundle["model"]

feature_columns = model_bundle["feature_columns"]
numerical_columns = model_bundle["numerical_columns"]
categorical_columns = model_bundle["categorical_columns"]

# Create example numerical inputs
sample_input = {}

for column in numerical_columns:
    sample_input[column] = 0

# Get valid categorical examples from the fitted encoder
categorical_encoder = (
    preprocessor.named_transformers_["cat"]
    .named_steps["encoder"]
)

for column, categories in zip(
    categorical_columns,
    categorical_encoder.categories_
):
    sample_input[column] = categories[0]

# Create a DataFrame in the original feature order
sample_df = pd.DataFrame(
    [sample_input],
    columns=feature_columns
)

print("Input data shape:", sample_df.shape)

# Step 1: Preprocessing
processed_data = preprocessor.transform(sample_df)

print("After preprocessing:", processed_data.shape)

# Step 2: Feature selection
selected_data = feature_selector.transform(processed_data)

print("After feature selection:", selected_data.shape)

# Step 3: Random Forest prediction
prediction = model.predict(selected_data)[0]

probabilities = model.predict_proba(selected_data)[0]

print("\nPrediction pipeline working successfully!")

if prediction == 1:
    print("Predicted class: Readmission within 30 days")
else:
    print("Predicted class: No readmission within 30 days")

print("Class 0 probability:", round(probabilities[0], 4))
print("Class 1 probability:", round(probabilities[1], 4))

print("\nThis was a technical test using example inputs.")