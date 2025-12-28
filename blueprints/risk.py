from flask import Blueprint, render_template, session, redirect, url_for

risk_bp = Blueprint("risk", __name__)

@risk_bp.route("/final_risk")
def final_risk():
    # User must be logged in
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    # Get risks from session (default = high risk)
    url_risk = session.get("url_risk", 90)
    kyc_risk = session.get("kyc_risk", 90)

    # ---- WEIGHTED RISK CALCULATION ----
    # URL = 40%, KYC = 60%
    final_score = int((url_risk * 0.4) + (kyc_risk * 0.6))

    # ---- DECISION LOGIC ----
    if final_score >= 70:
        decision = "❌ LOAN REJECTED"
        color = "danger"
        reason = "High fraud risk detected"
    elif final_score >= 40:
        decision = "⚠️ MANUAL REVIEW REQUIRED"
        color = "warning"
        reason = "Suspicious patterns found"
    else:
        decision = "✅ LOAN APPROVED"
        color = "success"
        reason = "Low fraud risk"

    return render_template(
        "final_risk.html",
        url_risk=url_risk,
        kyc_risk=kyc_risk,
        final_score=final_score,
        decision=decision,
        reason=reason,
        color=color
    )
