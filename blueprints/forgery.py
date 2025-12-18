from flask import Blueprint, render_template, request, current_app, session
from werkzeug.utils import secure_filename
import os
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np

forgery_bp = Blueprint('forgery', __name__)

@forgery_bp.route('/upload_income', methods=['GET','POST'])
def upload_income():
    if 'user_id' not in session:
        return redirect('/register')
    if request.method == 'POST':
        f = request.files['income_img']
        path = os.path.join(current_app.config['UPLOAD_FOLDER'], secure_filename(f.filename))
        os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
        f.save(path)
        model_path = os.path.join(current_app.config['ML_MODELS'],'forgery_cnn.h5')
        model = load_model(model_path)
        img = Image.open(path).convert('RGB').resize((224,224))
        arr = np.array(img)/255.0
        pred = model.predict(np.expand_dims(arr, axis=0))[0][0]
        label = "Forged" if pred >= 0.5 else "Genuine"
        return render_template('upload_income.html', result=label, score=float(pred))
    return render_template('upload_income.html')
