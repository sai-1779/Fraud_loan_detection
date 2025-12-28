from database import db
from datetime import datetime

class AdminAudit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(120))
    
    url_risk = db.Column(db.Integer, default=0)
    kyc_risk = db.Column(db.Integer, default=0)
    credit_risk = db.Column(db.Integer, default=0)
    forgery_risk = db.Column(db.Integer, default=0)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
