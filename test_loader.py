from model_loader import load_model_bundle

bundle = load_model_bundle()

print("\nALL 44 INPUT FEATURES:\n")

for index, column in enumerate(bundle["feature_columns"], start=1):
    print(index, column)

print("\nNUMERICAL FEATURES:\n")
print(bundle["numerical_columns"])

print("\nCATEGORICAL FEATURES:\n")
print(bundle["categorical_columns"])