import pandas as pd

df = pd.read_csv("data/PhiUSIIL_Phishing_URL_Dataset.csv")

print("Shape:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum().sort_values(ascending=False))

print("\nDuplicate rows:", df.duplicated().sum())

print("\nTarget distribution:")
print(df["label"].value_counts(dropna=False))

print("\nTarget proportions:")
print(df["label"].value_counts(normalize=True, dropna=False))

print("\nNumeric summary:")
print(df.describe().T)

print("\nSample rows:")
print(df.head(5).to_string())