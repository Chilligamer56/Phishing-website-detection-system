import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Toy dataset (replace later with real dataset)
data = {
    "long_url": [1, 0, 0, 1, 0],
    "has_ip": [1, 0, 0, 1, 0],
    "has_at": [1, 0, 0, 1, 0],
    "no_https": [1, 0, 0, 1, 0],
    "suspicious_words": [1, 0, 1, 1, 0],
    "many_dots": [1, 0, 0, 1, 0],
    "label": [1, 0, 1, 1, 0]  # 1 = Phishing, 0 = Legit
}

df = pd.DataFrame(data)

X = df.drop("label", axis=1)
y = df["label"]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump(model, "phishing_model.pkl")
print("Model trained and saved as phishing_model.pkl")
