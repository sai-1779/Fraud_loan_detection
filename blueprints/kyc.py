from flask import Blueprint, redirect, request, render_template, session, current_app
from werkzeug.utils import secure_filename
import os
from utils.ocr_utils import extract_text_from_image
from models import User
from database import db

kyc_bp = Blueprint('kyc', __name__)

ALLOWED = {'png','jpg','jpeg','pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.',1)[1].lower() in ALLOWED

@kyc_bp.route('/upload_kyc', methods=['GET','POST'])
def upload_kyc():
    if 'user_id' not in session:
        return redirect('/register')
    if request.method == 'POST':
        file = request.files['kyc_file']
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
            file.save(path)
            text = extract_text_from_image(path)
            # very simple extraction examples (regex)
            # You should add robust regex / checks for Aadhar/PAN
            user = User.query.get(session['user_id'])
            # set extracted fields if found
            db.session.commit()
            return render_template('upload_kyc.html', text=text)
    return render_template('upload_kyc.html')
