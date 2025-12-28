from flask import Blueprint, render_template, session, redirect, url_for, flash, jsonify
from models import User
from database import db
from models import AdminAudit

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/")
def admin_home():
    if session.get("user_role") != "admin":
        flash("Unauthorized access", "danger")
        return redirect(url_for("auth.dashboard"))

    users = User.query.all()
    return render_template("admin_home.html", users=users)


@admin_bp.route("/remove_admin/<int:user_id>", methods=["POST"])
def remove_admin(user_id):
    if session.get("user_role") != "admin":
        flash("Unauthorized action", "danger")
        return redirect(url_for("auth.dashboard"))

    user = User.query.get_or_404(user_id)

    # ❗ SAFETY: Admin cannot remove self
    if user.id == session["user_id"]:
        flash("You cannot remove your own admin rights", "warning")
        return redirect(url_for("admin.admin_home"))

    user.is_admin = False
    db.session.commit()

    flash(f"Admin rights removed from {user.email}", "success")
    return redirect(url_for("admin.admin_home"))
@admin_bp.route("/make_admin/<int:user_id>", methods=["POST"])
def make_admin(user_id):
    if session.get("user_role") != "admin":
        flash("Unauthorized access", "danger")
        return redirect(url_for("auth.dashboard"))

    # ❌ prevent multiple admins
    existing_admin = User.query.filter_by(is_admin=True).first()
    if existing_admin:
        flash(
            f"Admin already exists: {existing_admin.email}",
            "warning"
        )
        return redirect(url_for("admin.admin_home"))

    user = User.query.get_or_404(user_id)
    user.is_admin = True
    db.session.commit()

    flash(f"{user.email} is now an admin", "success")
    return redirect(url_for("admin.admin_home"))


@admin_bp.route("/audit")
def admin_audit():
    if session.get("user_role") != "admin":
        flash("Unauthorized", "danger")
        return redirect(url_for("auth.dashboard"))

    logs = AdminAudit.query.order_by(AdminAudit.timestamp.desc()).all()
    return render_template("admin_audit.html", logs=logs)
@admin_bp.route("/register", methods=["POST"])
def admin_register():
    return jsonify({"message": "Admin registered"})

@admin_bp.route("/logs", methods=["GET"])
def admin_logs():
    return jsonify({"message": "Admin logs"})

@admin_bp.route("/risk-scores")
def risk_scores():
    if session.get("user_role") != "admin":
        return redirect(url_for("auth.dashboard"))

    audits = AdminAudit.query.order_by(AdminAudit.created_at.desc()).all()
    return render_template("admin_risk_scores.html", audits=audits)