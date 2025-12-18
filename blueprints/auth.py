from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import db
from models import User
from werkzeug.security import generate_password_hash, check_password_hash

# in blueprints/auth.py
from flask import Blueprint, render_template, session, redirect, url_for

auth_bp = Blueprint('auth', __name__)

# existing routes...

# Option 1: register endpoint inside blueprint with explicit name 'dashboard'
@auth_bp.route('/dashboard', endpoint='dashboard')
def dashboard_view():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    return render_template('dashboard.html')

@auth_bp.route('/')
def index():
    return render_template('landing.html')


# @auth_bp.route('/')
# def index():
#     return redirect(url_for('auth.login'))

@auth_bp.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])
        if User.query.filter_by(email=email).first():
            flash("Email exists")
            return render_template('register.html')
        user = User(name=name, email=email, password=password)
        db.session.add(user)
        db.session.commit()
        flash("Registered. Please login.")
        return redirect(url_for('auth.login'))
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        pw = request.form['password']
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, pw):
            session['user_id'] = user.id
            session['email'] = user.email
            return redirect(url_for('auth.dashboard'))
        flash("Invalid credentials")
    return render_template('login.html')



@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))

