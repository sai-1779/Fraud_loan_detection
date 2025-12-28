from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from database import db
from models import User

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

# -------------------------
# LANDING PAGE
# -------------------------
@auth_bp.route("/")
def index():
    if session.get("user_id"):
        return redirect(url_for("auth.dashboard"))
    return render_template("landing.html")

# -------------------------
# REGISTER
# -------------------------
@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = generate_password_hash(request.form["password"])

        if User.query.filter_by(email=email).first():
            flash("Email already exists", "danger")
            return redirect(url_for("auth.register"))

        user = User(
            name=name,
            email=email,
            password=password,
            is_verified=True,
            is_admin=False
        )

        db.session.add(user)
        db.session.commit()

        flash("Registration successful. Please login.", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html")

# -------------------------
# LOGIN
# -------------------------
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if not user or not check_password_hash(user.password, password):
            flash("Invalid credentials", "danger")
            return redirect(url_for("auth.login"))

        if not user.is_verified:
            flash("Please complete verification first", "warning")
            return redirect(url_for("auth.index"))

        session.clear()
        session["user_id"] = user.id
        session["email"] = user.email
        session["user_role"] = "admin" if user.is_admin else "user"

        return redirect(url_for("auth.dashboard"))

    return render_template("login.html")

# -------------------------
# DASHBOARD
# -------------------------
@auth_bp.route("/dashboard")
def dashboard():
    if not session.get("user_id"):
        return redirect(url_for("auth.login"))
    return render_template("dashboard.html")

# -------------------------
# LOGOUT
# -------------------------
@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.index"))
