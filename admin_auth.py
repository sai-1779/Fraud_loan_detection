# ============================================
# admin_auth.py - Admin Authentication
# ============================================

from flask import Blueprint, render_template, request, redirect, url_for, session, flash
import functools

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Simple admin credentials (in production, use database)
ADMIN_CREDENTIALS = {
    'username': 'admin',
    'password': 'admin'  # Change this in production!
}

def admin_login_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if not session.get('admin_logged_in'):
            return redirect(url_for('admin.admin_login'))
        return view(**kwargs)
    return wrapped_view

@admin_bp.route('/login', methods=['GET', 'POST'])
def admin_login():
    """Admin login page"""
    if session.get('admin_logged_in'):
        return redirect(url_for('admin.admin_dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        if username == ADMIN_CREDENTIALS['username'] and password == ADMIN_CREDENTIALS['password']:
            session['admin_logged_in'] = True
            session['admin_username'] = username
            return redirect(url_for('admin.admin_dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('admin/login.html')

@admin_bp.route('/logout')
def admin_logout():
    """Admin logout"""
    session.pop('admin_logged_in', None)
    session.pop('admin_username', None)
    flash('Logged out successfully', 'success')
    return redirect(url_for('admin.admin_login'))

@admin_bp.route('/dashboard')
@admin_login_required
def admin_dashboard():
    """Admin dashboard"""
    return render_template('admin/dashboard.html', 
                         username=session.get('admin_username', 'Admin'))

# Register the blueprint in your main app
# In main.py: app.register_blueprint(admin_bp)