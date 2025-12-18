from datetime import datetime
from database import db

from datetime import datetime
from database import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    # Basic details
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False, index=True)
    password = db.Column(db.String(200), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)

    # KYC details
    aadhar_number = db.Column(db.String(12), unique=True, nullable=True)
    pan_number = db.Column(db.String(10), unique=True, nullable=True)
    phone = db.Column(db.String(15), unique=True, nullable=True)
    kyc_verified = db.Column(db.Boolean, default=False)

    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __repr__(self):
        return f'<User {self.email}>'


class DeviceLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    ip = db.Column(db.String(50))
    user_agent = db.Column(db.String(300))
    fingerprint = db.Column(db.String(300))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class URLCheck(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    url = db.Column(db.String(1000))
    prediction = db.Column(db.String(50))
    score = db.Column(db.Float)
    checked_on = db.Column(db.DateTime, default=datetime.utcnow)

class FraudAlert(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    module = db.Column(db.String(100))
    description = db.Column(db.String(500))
    risk_score = db.Column(db.Float)
    created_on = db.Column(db.DateTime, default=datetime.utcnow)
