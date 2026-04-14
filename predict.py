import pandas as pd
import joblib

print("Loading model...")

model = joblib.load("models/extratrees_model.pkl")
feature_columns = joblib.load("models/feature_columns.pkl")

print("Model loaded")

# ========================
# Load new data
# ========================
file_path = "data/raw/unsw_nb15.csv"
df = pd.read_csv(file_path)

# Drop unused columns
X = df.drop(columns=["label", "attack_cat"], errors="ignore")

# Encode categorical columns
X = pd.get_dummies(X)

# Align columns with training features
X = X.reindex(columns=feature_columns, fill_value=0)

print("Running predictions...")

predictions = model.predict(X)
probabilities = model.predict_proba(X)[:, 1]

# Avoid exact 0.0 and 1.0 for better dashboard visualization
probabilities = probabilities.clip(0.01, 0.99)

# ========================
# Add results to dataframe
# ========================
df["prediction"] = predictions
df["confidence"] = probabilities

# ========================
# Create severity levels
# ========================
def get_severity(score):
    if score > 0.9:
        return "critical"
    elif score > 0.7:
        return "high"
    elif score > 0.4:
        return "medium"
    else:
        return "low"

df["severity"] = df["confidence"].apply(get_severity)

# Optional readable message column
df["message"] = df["prediction"].apply(
    lambda x: "Suspicious traffic detected" if x == 1 else "Normal traffic"
)

# ========================
# Save results
# ========================
df.to_csv("outputs/predictions.csv", index=False)

print("\nPredictions completed!")

print("\nSample output:")
print(df[["prediction", "confidence", "severity", "message"]].head())