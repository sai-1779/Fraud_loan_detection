from flask import Blueprint, render_template, request, session, redirect, url_for
import os
from werkzeug.utils import secure_filename

from utils.ocr_utils import extract_text_from_image

kyc_bp = Blueprint("kyc", __name__, url_prefix="/kyc")

UPLOAD_FOLDER = "static/uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@kyc_bp.route("/upload_kyc", methods=["GET", "POST"])
def upload_kyc():
    # 🔐 User must be logged in
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "GET":
        return render_template("upload_kyc.html")

    # ---------- POST ----------
    file = request.files.get("document")

    if not file or file.filename == "":
        session["kyc_risk"] = 90  # ❗ HIGH RISK
        return render_template(
            "kyc_result.html",
            status="FAILED",
            reason="No document uploaded",
            extracted_text="",
            image_url="",
            risk_score=90
        )

    if not allowed_file(file.filename):
        session["kyc_risk"] = 85  # ❗ HIGH RISK
        return render_template(
            "kyc_result.html",
            status="FAILED",
            reason="Invalid file type. Upload JPG or PNG only.",
            extracted_text="",
            image_url="",
            risk_score=85
        )

    # Save file
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    filename = secure_filename(file.filename)
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)

    # OCR processing
    try:
        extracted_text = extract_text_from_image(filepath)
    except Exception as e:
        session["kyc_risk"] = 80  # ❗ OCR failure = high risk
        return render_template(
            "kyc_result.html",
            status="FAILED",
            reason="OCR engine not available (Tesseract not configured)",
            extracted_text=str(e),
            image_url=url_for("static", filename=f"uploads/{filename}"),
            risk_score=80
        )

    # ---------- VALIDATION LOGIC ----------
    extracted_text_lower = extracted_text.lower()

    keywords = [
        "aadhaar", "pan", "government",
        "india", "identity", "date of birth"
    ]
    match_count = sum(1 for k in keywords if k in extracted_text_lower)

    if match_count >= 2:
        status = "PASSED"
        reason = "Valid government ID detected"
        kyc_risk = 10   # ✅ LOW RISK
    else:
        status = "FAILED"
        reason = "Uploaded document does not appear to be a valid ID"
        kyc_risk = 80   # ❗ HIGH RISK

    # ✅ STORE KYC RISK IN SESSION
    session["kyc_risk"] = kyc_risk

    return render_template(
        "kyc_result.html",
        status=status,
        reason=reason,
        extracted_text=extracted_text,
        image_url=url_for("static", filename=f"uploads/{filename}"),
        risk_score=kyc_risk
    )
@kyc_bp.route("/verify", methods=["GET"])
def kyc_page():
    return render_template("kyc.html")