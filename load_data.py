import pandas as pd

print("Starting script...")

file_path = "data/raw/unsw_nb15.csv"
print("Trying to load file from:", file_path)

df = pd.read_csv(file_path)

print("Dataset loaded successfully")
print("Shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())

print("\nLabel distribution:")
print(df["label"].value_counts())

print("\nAttack categories:")
print(df["attack_cat"].value_counts())