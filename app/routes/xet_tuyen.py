from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from ..models import db, HsoXettuyen

xettuyen = Blueprint('xettuyen', __name__)

@xettuyen.route('/quan-ly-xettuyen')
@login_required
def quan_ly_xettuyen():
    hosos = HsoXettuyen.query.all()
    return render_template('admin/quan_ly_xettuyen.html', hosos=hosos)

@xettuyen.route('/xettuyen/them', methods=['POST'])
@login_required
def them_hoso():
    ma = request.form.get('MaHSO')
    ma_tk = request.form.get('MaTK') or None  # Cho phép NULL
    hoten = request.form.get('HoTen')
    cccd = request.form.get('CCCD')
    sdt = request.form.get('SDT')
    
    if HsoXettuyen.query.get(ma):
        flash('Mã hồ sơ đã tồn tại!', 'danger')
    else:
        hs = HsoXettuyen(MaHSO=ma, MaTK=ma_tk, HoTen=hoten, CCCD=cccd, SDT=sdt)
        db.session.add(hs)
        db.session.commit()
        flash('Thêm hồ sơ thành công!', 'success')
    return redirect(url_for('xettuyen.quan_ly_xettuyen'))

@xettuyen.route('/xettuyen/xoa/<ma>')
@login_required
def xoa_hoso(ma):
    hs = HsoXettuyen.query.get_or_404(ma)
    db.session.delete(hs)
    db.session.commit()
    flash('Đã xóa hồ sơ!', 'success')
    return redirect(url_for('xettuyen.quan_ly_xettuyen'))