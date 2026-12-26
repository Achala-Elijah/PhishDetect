import joblib

from pathlib import Path
from preprocessing import X, y

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder


# Identify categorical and numerical features
categorical_columns = X.select_dtypes(
    include=["object", "category"]
).columns.tolist()

numerical_columns = X.select_dtypes(
    include=["number", "bool"]
).columns.tolist()

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Preprocessing pipeline
preprocessor = ColumnTransformer(
    transformers=[
        ("categorical", OneHotEncoder(handle_unknown="ignore"),
         categorical_columns),
        ("numerical", "passthrough", numerical_columns)
    ]
)

# Classifier
classifier = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)

# Complete pipeline
pipeline = Pipeline([
    ("preprocessing", preprocessor),
    ("classifier", classifier)
])

# Train
pipeline.fit(X_train, y_train)

# Save model
Path("models").mkdir(exist_ok=True)

joblib.dump(pipeline, "models/phishing_model.joblib")

print("\nTraining completed successfully!")
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
print("Input features:", X.shape[1])
print("Model saved successfully!")