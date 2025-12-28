from flask import Blueprint, render_template, request, session, redirect, url_for
import os
from werkzeug.utils import secure_filename
from utils.forgery_utils import analyze_document_forgery

forgery_bp = Blueprint("forgery", __name__)

UPLOAD_FOLDER = "static/uploads/forgery"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@forgery_bp.route("/upload_forgery", methods=["GET", "POST"])
def upload_forgery():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "GET":
        return render_template("upload_forgery.html")

    file = request.files.get("document")

    if not file or file.filename == "":
        session["forgery_risk"] = 90
        return render_template(
            "forgery_result.html",
            risk_score=90,
            reasons=["No document uploaded"],
            image_url=""
        )

    if not allowed_file(file.filename):
        session["forgery_risk"] = 85
        return render_template(
            "forgery_result.html",
            risk_score=85,
            reasons=["Invalid file type"],
            image_url=""
        )

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    filename = secure_filename(file.filename)
    path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(path)

    risk, reasons = analyze_document_forgery(path)

    session["forgery_risk"] = risk

    return render_template(
        "forgery_result.html",
        risk_score=risk,
        reasons=reasons,
        image_url=url_for("static", filename=f"uploads/forgery/{filename}")
    )
