from flask import Blueprint, render_template, request, session
import joblib
import os

credit_bp = Blueprint("credit", __name__, url_prefix="/credit")

MODEL_PATH = "ml_models/credit_model.pkl"

@credit_bp.route("/credit_predict", methods=["GET", "POST"])
def credit_predict():

    if request.method == "POST":

        if not os.path.exists(MODEL_PATH):
            return render_template(
                "credit_result.html",
                status="FAILED",
                risk_score=90,
                reason="Credit risk model missing"
            )

        model = joblib.load(MODEL_PATH)

        # Form inputs
        age = int(request.form.get("age", 0))
        income = int(request.form.get("income", 0))
        loan_amount = int(request.form.get("loan_amount", 0))
        credit_score = int(request.form.get("credit_score", 0))
        existing_loans = int(request.form.get("existing_loans", 0))


        features = [[
            age, income, loan_amount, credit_score, existing_loans
        ]]

        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0][1]

        risk_score = int(probability * 100)

        session["credit_risk"] = risk_score

        if prediction == 1:
            status = "HIGH RISK"
            reason = "Applicant has high probability of default"
        else:
            status = "LOW RISK"
            reason = "Applicant appears creditworthy"

        return render_template(
            "credit_result.html",
            status=status,
            risk_score=risk_score,
            reason=reason
        )

    return render_template("credit_form.html")
@credit_bp.route("/check", methods=["GET"])
def credit_page():
    return render_template("credit_form.html")