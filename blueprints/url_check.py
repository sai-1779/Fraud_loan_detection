from flask import Blueprint, redirect, render_template, request, session, current_app
import os, pickle, re
from models import URLCheck, User
from database import db
from utils.url_features import extract_url_features

url_bp = Blueprint('url', __name__)

# load models (lazy load to avoid startup error)
def load_models():
    base = current_app.config['ML_MODELS']
    model = pickle.load(open(os.path.join(base, "url_model.pkl"), "rb"))
    vect = pickle.load(open(os.path.join(base, "url_vectorizer.pkl"), "rb"))
    return model, vect

@url_bp.route('/check_url', methods=['GET','POST'])
def check_url():
    if 'user_id' not in session:
        return redirect('/register')
    if request.method == 'POST':
        url = request.form['loan_url']
        model, vect = load_models()
        cleaned = re.sub(r'^https?://', '', url).strip().lower()
        x = vect.transform([cleaned])
        pred = model.predict_proba(x)[0][1] if hasattr(model, 'predict_proba') else model.predict(x)[0]
        label = "Fraud" if pred >= 0.5 else "Safe"
        # Save
        rec = URLCheck(user_id=session['user_id'], url=url, prediction=label, score=float(pred))
        db.session.add(rec); db.session.commit()
        return render_template('result.html', url=url, label=label, score=pred)
    return render_template('check_url.html')
