from flask import Blueprint, redirect, render_template, request, session, current_app
import os, pickle, numpy as np

credit_bp = Blueprint('credit', __name__)

@credit_bp.route('/credit_predict', methods=['GET','POST'])
def credit_predict():
    if 'user_id' not in session:
        return redirect('/register')
    if request.method == 'POST':
        # collect features from form (example)
        features = [
            float(request.form.get('age',0)),
            float(request.form.get('income',0)),
            float(request.form.get('debt',0)),
            float(request.form.get('num_loans',0))
        ]
        base = current_app.config['ML_MODELS']
        model = pickle.load(open(os.path.join(base,'credit_model.pkl'), 'rb'))
        prob = model.predict_proba([features])[0][1] if hasattr(model,'predict_proba') else model.predict([features])[0]
        risk = "High" if prob >= 0.5 else "Low"
        return render_template('credit_result.html', prob=prob, risk=risk)
    return render_template('credit_form.html')
