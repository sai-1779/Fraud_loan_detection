from flask import Blueprint, session, current_app
from models import FraudAlert, URLCheck, DeviceLog, User
from database import db
import numpy as np

risk_bp = Blueprint('risk', __name__)

def compute_risk(user_id):
    # Example: weighted scores from modules
    url_scores = [r.score for r in URLCheck.query.filter_by(user_id=user_id).all()]
    device_count = DeviceLog.query.filter_by(user_id=user_id).count()
    # simple heuristics:
    url_risk = np.mean(url_scores) if url_scores else 0.0
    device_risk = 0.8 if device_count > 3 else 0.1*device_count
    # add other checks (credit model, forgery flags) - here placeholders
    total = 0.6*url_risk + 0.3*device_risk
    return total

@risk_bp.route('/assess_user/<int:user_id>')
def assess_user(user_id):
    score = compute_risk(user_id)
    if score > 0.5:
        alert = FraudAlert(user_id=user_id, module='aggregator', description='High risk detected', risk_score=score)
        db.session.add(alert); db.session.commit()
        return f"User {user_id} flagged. Risk score {score}"
    return f"User {user_id} safe. Risk score {score}"
