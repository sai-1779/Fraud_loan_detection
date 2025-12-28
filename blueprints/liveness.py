from flask import Blueprint, render_template, request, session, redirect, url_for
import base64
import os
from datetime import datetime

liveness_bp = Blueprint("liveness", __name__)

@liveness_bp.route("/liveness", methods=["GET"])
def liveness_page():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    return render_template("liveness.html")


@liveness_bp.route("/liveness_verify", methods=["POST"])
def verify():
    img_data = request.form.get("image")

    if not img_data:
        return render_template(
            "liveness_result.html",
            risk=90,
            reason="No image captured"
        )

    # Decode base64 image
    img_data = img_data.split(",")[1]
    img_bytes = base64.b64decode(img_data)

    os.makedirs("static/selfies", exist_ok=True)
    filename = f"selfie_{datetime.now().timestamp()}.png"
    path = os.path.join("static/selfies", filename)

    with open(path, "wb") as f:
        f.write(img_bytes)

    # ✅ Liveness Risk (demo logic)
    risk = 15
    reason = "Webcam liveness completed successfully"

    session["liveness_risk"] = risk

    return render_template(
        "liveness_result.html",
        risk=risk,
        image_path=path,
        reason=reason
    )
