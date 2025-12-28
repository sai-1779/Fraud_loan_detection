from flask import Blueprint, render_template, session, redirect, url_for
from models import AdminAudit
from database import db

final_bp = Blueprint("final", __name__, url_prefix="/final")

@final_bp.route("/risk")
def final_risk():

    # 🔐 Login check
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    # 🔍 DEBUG (VERY IMPORTANT)
    print("SESSION DATA:", dict(session))

    # ✅ READ SESSION VALUES (default = 0)
    kyc = session.get("kyc_risk", 0)
    credit = session.get("credit_risk", 0)
    forgery = session.get("forgery_risk", 0)
    liveness = session.get("liveness_risk", 0)

    # ✅ FINAL SCORE LOGIC
    final_score = int((kyc + credit + forgery + liveness) / 4)

    # ✅ STATUS
    if final_score >= 80:
        status = "HIGH FRAUD RISK"
        verdict = "Loan application appears DANGEROUS"
    elif final_score >= 40:
        status = "MEDIUM FRAUD RISK"
        verdict = "Loan application needs MANUAL REVIEW"
    else:
        status = "LOW FRAUD RISK"
        verdict = "Loan application appears SAFE"
    audit = AdminAudit(
    user_email=session.get("email"),
    url_risk=session.get("url_risk", 0),
    kyc_risk=session.get("kyc_risk", 0),
    credit_risk=session.get("credit_risk", 0),
    forgery_risk=session.get("forgery_risk", 0),
    )

    db.session.add(audit)
    db.session.commit()

    return render_template(
        "final_risk.html",
        kyc=kyc,
        credit=credit,
        forgery=forgery,
        liveness=liveness,
        final_score=final_score,
        status=status,
        verdict=verdict
    )
