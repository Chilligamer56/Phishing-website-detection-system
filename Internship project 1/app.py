from flask import Flask, render_template, request
import joblib
import os
from feature_extraction import extract_features

app = Flask(__name__)

# ----------------------------
# Load trained model
# ----------------------------
MODEL_PATH = "phishing_model.pkl"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "Model file not found. Run model.py first to generate phishing_model.pkl"
    )

model = joblib.load(MODEL_PATH)


# ----------------------------
# Main route
# ----------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    url = ""   # IMPORTANT: keeps URL in input after submit

    if request.method == "POST":
        # 1. Read and normalize URL
        url = request.form.get("url", "").strip()

        if url and not url.startswith(("http://", "https://")):
            url = "http://" + url

        # 2. Extract features + explanations
        features, reasons = extract_features(url, explain=True)

        # 3. Model prediction (phishing probability)
        proba = model.predict_proba([features])[0][1]
        risk = round(proba * 100, 2)

        # 4. Human-readable label (semantic, not absolute)
        if proba >= 0.7:
            label = "High Risk Phishing Website"
        elif proba >= 0.3:
            label = "Suspicious Website"
        else:
            label = "Low Risk Website"

        # 5. Pack result for UI
        result = {
            "label": label,
            "risk": risk,
            "reasons": reasons
        }

        # Debug (safe to remove later)
        print("DEBUG RESULT →", result)

    # 6. Render page (ALWAYS send url back)
    return render_template(
        "index.html",
        result=result,
        url=url
    )


# ----------------------------
# Run app
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)
