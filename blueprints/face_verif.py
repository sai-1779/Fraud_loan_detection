from flask import Blueprint, render_template, redirect, session

face_bp = Blueprint('face', __name__)

@face_bp.route('/upload_reference')
def upload_reference():
    if 'user_id' not in session:
        return redirect('/login')

    return render_template(
        "message.html",
        title="Face Verification",
        message="Face verification is currently disabled due to system limitations. "
                "This module is designed and will be enabled in future releases."
    )
