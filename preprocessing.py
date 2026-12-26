import pandas as pd

# Load original dataset
df = pd.read_csv("data/PhiUSIIL_Phishing_URL_Dataset.csv")

# Remove duplicate URLs
df = df.drop_duplicates(subset=["URL"]).copy()

# Remove columns not used for training
df = df.drop(
    columns=["URL", "Domain", "FILENAME", "Title"],
    errors="ignore"
)

# Separate features and target
X = df.drop(columns=["label"])
y = df["label"]

print("Preprocessing completed!")
print("Dataset shape:", df.shape)
print("Features shape:", X.shape)
print("Target shape:", y.shape)