from flask import Blueprint, render_template

face_bp = Blueprint('face', __name__)

@face_bp.route('/face')
def face_disabled():
    return render_template(
        'message.html',
        title="Face Verification Disabled",
        message="Face verification is temporarily unavailable."
    )
