from flask import Blueprint, render_template, request
import joblib
import os
import re

url_bp = Blueprint("url", __name__)
MODEL_PATH = "models/url_model.pkl"

# simple keyword rules (very important)
SUSPICIOUS_KEYWORDS = [
    "free", "instant", "verify", "loan-now", "cash",
    "bonus", "click", "secure-login", "update"
]

@url_bp.route("/check_url", methods=["GET", "POST"])
def check_url():
    result = None
    risk_score = None
    reasons = []
    checked_url = None

    if request.method == "POST":
        checked_url = request.form.get("loan_url").lower()

        # -------- rule based signals ----------
        for word in SUSPICIOUS_KEYWORDS:
            if word in checked_url:
                reasons.append(f"Contains suspicious keyword: '{word}'")

        if re.search(r"\d{3,}", checked_url):
            reasons.append("URL contains long numeric sequence")

        if checked_url.startswith("http://"):
            reasons.append("Uses insecure HTTP instead of HTTPS")

        # -------- ML prediction ----------
        if not os.path.exists(MODEL_PATH):
            result = "ML model not found"
            risk_score = 0
        else:
            model, vectorizer = joblib.load(MODEL_PATH)
            X = vectorizer.transform([checked_url])
            prob = model.predict_proba(X)[0]

            fraud_probability = prob[1]  # probability of fraud
            ml_score = int(fraud_probability * 100)

            rule_score = len(reasons) * 10
            risk_score = min(100, ml_score + rule_score)

        # -------- Final decision ----------
        if risk_score >= 60:
            result = "🚨 FRAUD LIKELY"
        elif risk_score >= 30:
            result = "⚠️ SUSPICIOUS"
        else:
            result = "✅ URL APPEARS SAFE"

        if not reasons:
            reasons.append("No obvious suspicious patterns detected")

    return render_template(
        "check_url.html",
        checked_url=checked_url,
        result=result,
        risk_score=risk_score,
        reasons=reasons
    )
