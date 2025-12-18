from flask import Blueprint, render_template, request, session, current_app, jsonify
import os, pickle, cv2, face_recognition, numpy as np
from werkzeug.utils import secure_filename
from models import User
from database import db

face_bp = Blueprint('face', __name__)

@face_bp.route('/upload_reference', methods=['GET','POST'])
def upload_reference():
    if 'user_id' not in session:
        return redirect('/register')
    if request.method == 'POST':
        f = request.files['ref_img']
        filename = secure_filename(f.filename)
        path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
        f.save(path)
        # encode face and store
        enc = None
        img = face_recognition.load_image_file(path)
        encs = face_recognition.face_encodings(img)
        if len(encs) == 0:
            return "No face detected"
        enc = encs[0]
        # append to face_encodings file
        base = current_app.config['ML_MODELS']
        enc_file = os.path.join(base, 'face_encodings.pkl')
        if os.path.exists(enc_file):
            encs_db = pickle.load(open(enc_file,'rb'))
        else:
            encs_db = {}
        encs_db[str(session['user_id'])] = enc
        pickle.dump(encs_db, open(enc_file,'wb'))
        return "Reference saved"
    return render_template('face_capture.html')

@face_bp.route('/verify_live', methods=['POST'])
def verify_live():
    # Accept an uploaded capture image from user (for simplicity)
    if 'user_id' not in session:
        return jsonify({'status':'error','msg':'login required'}), 401
    f = request.files['capture']
    path = os.path.join(current_app.config['UPLOAD_FOLDER'], secure_filename(f.filename))
    f.save(path)
    img = face_recognition.load_image_file(path)
    encs = face_recognition.face_encodings(img)
    if not encs:
        return jsonify({'status':'fail','msg':'no_face_detected'})
    enc = encs[0]
    base = current_app.config['ML_MODELS']
    enc_file = os.path.join(base, 'face_encodings.pkl')
    if not os.path.exists(enc_file):
        return jsonify({'status':'fail','msg':'no_reference'})
    ref_encs = pickle.load(open(enc_file,'rb'))
    match_found = False
    for uid, ref in ref_encs.items():
        dist = np.linalg.norm(ref - enc)
        if dist < 0.6:
            match_found = True
            matched_uid = uid
            break
    return jsonify({'match': match_found, 'distance': float(dist)})
