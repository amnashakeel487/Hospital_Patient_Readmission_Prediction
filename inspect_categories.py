from model_loader import load_model_bundle

bundle = load_model_bundle()

preprocessor = bundle["preprocessor"]
categorical_columns = bundle["categorical_columns"]

# Get the fitted categorical encoder
encoder = (
    preprocessor.named_transformers_["cat"]
    .named_steps["encoder"]
)

print("\nCATEGORICAL FEATURE OPTIONS")
print("=" * 60)

for column, categories in zip(
    categorical_columns,
    encoder.categories_
):
    print(f"\n{column}")
    print("Number of categories:", len(categories))
    print("Available values:", categories.tolist())
