import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib
import os

# Path to the dataset
DATA_PATH = os.path.join("data", "diabetes.csv")

def main():
    # 1. Load data
    df = pd.read_csv(DATA_PATH)
    print("First 5 rows of data:")
    print(df.head())

    # 2. Split into features (X) and target (y)
    # Most Pima datasets use "Outcome" as the target column (0 = no diabetes, 1 = diabetes)
    X = df.drop("Outcome", axis=1)
    y = df["Outcome"]

    # 3. Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # 4. Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # 5. Train model
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train_scaled, y_train)

    # Save feature names for importance
    feature_importance = pd.DataFrame({
    "feature": X.columns,
    "importance": np.abs(model.coef_[0])
    }).sort_values("importance", ascending=False)

    feature_importance.to_csv("feature_importance.csv", index=False)
    print("Saved feature importance.")

    # 6. Evaluate
    y_pred = model.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    print(f"Model accuracy: {acc:.3f}")

    # 7. Save model + scaler
    joblib.dump(model, "diabetes_model.pkl")
    joblib.dump(scaler, "scaler.pkl")
    print("Saved diabetes_model.pkl and scaler.pkl")

if __name__ == "__main__":
    main()