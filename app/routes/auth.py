from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash
from ..models import db, QuanTri

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('cms.dashboard'))

    if request.method == 'POST':
        tendn = request.form.get('MaQT')  # Dùng TenDN để đăng nhập
        matkhau = request.form.get('MatKhau')

        admin = QuanTri.query.filter_by(TenDN=tendn).first()

        if admin and admin.check_password(matkhau):
            login_user(admin)
            flash(f'Chào mừng {admin.TenDN} đã đăng nhập!', 'success')
            return redirect(url_for('cms.dashboard'))
        else:
            flash('Tên đăng nhập hoặc mật khẩu không đúng!', 'danger')

    return render_template('admin/login.html')


@auth.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Bạn đã đăng xuất.', 'info')
    return redirect(url_for('auth.login'))