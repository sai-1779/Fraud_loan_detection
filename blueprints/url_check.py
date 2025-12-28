from flask import Blueprint, render_template, request, session
import joblib
import os
from utils.url_features import extract_url_features

url_bp = Blueprint("url", __name__)

MODEL_PATH = os.path.join("ml_models", "url_model.pkl")

@url_bp.route("/check_url", methods=["GET", "POST"])
def check_url():
    if request.method == "POST":
        loan_url = request.form.get("loan_url", "").strip()

        if not os.path.exists(MODEL_PATH):
            return render_template(
                "check_url.html",
                result="❌ URL detection model not found",
                checked_url=loan_url,
                risk_score=0,
                reasons=["Model file missing"]
            )

        # ✅ LOAD MODEL
        model = joblib.load(MODEL_PATH)

        # ✅ FEATURE EXTRACTION (7 features)
        features = extract_url_features(loan_url)

        # ✅ PREDICTION
        prediction = model.predict([features])[0]
        probability = model.predict_proba([features])[0]
        fraud_prob = probability[1]  # class=1 → fraud

        # ✅ RISK SCORE (0–100)
        risk_score = int(fraud_prob * 100)
        session["url_risk"] = risk_score

        # ✅ EXPLANATION LOGIC
        reasons = []
        url_lower = loan_url.lower()

        if "free" in url_lower:
            reasons.append("Contains suspicious word: free")
        if "loan" in url_lower:
            reasons.append("Contains loan bait keyword")
        if "cash" in url_lower:
            reasons.append("Contains instant cash keyword")
        if "-" in loan_url:
            reasons.append("Hyphenated domain (common in phishing)")
        if loan_url.startswith("http://"):
            reasons.append("No HTTPS encryption")
        if any(char.isdigit() for char in loan_url):
            reasons.append("Contains numbers in domain")

        if not reasons:
            reasons.append("No suspicious patterns detected")

        result = (
            "⚠️ URL IS LIKELY FRAUDULENT"
            if prediction == 1
            else "✅ URL APPEARS SAFE"
        )

        return render_template(
            "check_url.html",
            result=result,
            checked_url=loan_url,
            risk_score=risk_score,
            reasons=reasons
        )

    return render_template("check_url.html")
