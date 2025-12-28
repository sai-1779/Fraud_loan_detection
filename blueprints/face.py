from flask import Blueprint, render_template, request, session, redirect, url_for
import os
from werkzeug.utils import secure_filename
from utils.face_utils import face_verification
from utils.face_liveness import verify_face_and_liveness

face_bp = Blueprint("face", __name__)

UPLOAD_FOLDER = "static/uploads/faces"
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@face_bp.route("/face_verify", methods=["GET", "POST"])
def face_verify():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "GET":
        return render_template("upload_face.html")

    ref = request.files.get("reference")
    live = request.files.get("selfie")

    if not ref or not live:
        session["face_risk"] = 90
        return render_template(
            "face_result.html",
            risk_score=90,
            reasons=["Both images are required"],
            ref_url="",
            live_url=""
        )

    if not allowed_file(ref.filename) or not allowed_file(live.filename):
        session["face_risk"] = 85
        return render_template(
            "face_result.html",
            risk_score=85,
            reasons=["Invalid image format"],
            ref_url="",
            live_url=""
        )

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    ref_name = secure_filename(ref.filename)
    live_name = secure_filename(live.filename)

    ref_path = os.path.join(UPLOAD_FOLDER, ref_name)
    live_path = os.path.join(UPLOAD_FOLDER, live_name)

    ref.save(ref_path)
    live.save(live_path)

    risk, reasons = face_verification(ref_path, live_path)

    session["face_risk"] = risk

    return render_template(
        "face_result.html",
        risk_score=risk,
        reasons=reasons,
        ref_url=url_for("static", filename=f"uploads/faces/{ref_name}"),
        live_url=url_for("static", filename=f"uploads/faces/{live_name}")
    )
@face_bp.route("/face_liveness")
def face_liveness():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    risk, reasons, image_path = verify_face_and_liveness()

    session["liveness_risk"] = risk

    return render_template(
        "face_result.html",
        risk_score=risk,
        reasons=reasons,
        image_path=image_path
    )