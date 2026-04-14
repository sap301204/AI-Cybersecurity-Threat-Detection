import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

print("Loading dataset...")

file_path = "data/raw/unsw_nb15.csv"
df = pd.read_csv(file_path)

print("Dataset loaded")

# =========================
# Step 1: Separate target
# =========================
target_col = "label"

X = df.drop(columns=["label", "attack_cat"])
y = df[target_col]

# =========================
# Step 2: Encode categorical columns
# =========================
print("Encoding categorical columns...")

X = pd.get_dummies(X)

print("Encoding done")

# =========================
# Step 3: Train/Test Split
# =========================
print("Splitting data...")

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Split complete")

# =========================
# Step 4: Train Model
# =========================
print("Training model...")

model = ExtraTreesClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

print("Model training complete")

# =========================
# Step 5: Predictions
# =========================
print("Making predictions...")

y_pred = model.predict(X_test)

# =========================
# Step 6: Evaluation
# =========================
accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# =========================
# Step 7: Save model
# =========================
print("\nSaving model...")

joblib.dump(model, "models/extratrees_model.pkl")
joblib.dump(X.columns.tolist(), "models/feature_columns.pkl")

print("Model saved successfully!")