from flask import Blueprint, render_template, session, redirect, url_for

risk_bp = Blueprint("risk", __name__)

@risk_bp.route("/final_risk")
def final_risk():
    # User must be logged in
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    # Get individual risks (default = 0)
    url_risk = session.get("url_risk", 0)
    kyc_risk = session.get("kyc_risk", 0)
    credit_risk = session.get("credit_risk", 0)

    # Weighted average (real-world logic)
    final_score = int(
        (url_risk * 0.4) +
        (kyc_risk * 0.35) +
        (credit_risk * 0.25)
    )

    if final_score >= 70:
        status = "HIGH FRAUD RISK"
        verdict = "Loan application should be REJECTED"
    elif final_score >= 40:
        status = "MEDIUM FRAUD RISK"
        verdict = "Manual verification required"
    else:
        status = "LOW FRAUD RISK"
        verdict = "Loan application appears SAFE"

    return render_template(
        "final_risk.html",
        url_risk=url_risk,
        kyc_risk=kyc_risk,
        credit_risk=credit_risk,
        final_score=final_score,
        status=status,
        verdict=verdict
    )
