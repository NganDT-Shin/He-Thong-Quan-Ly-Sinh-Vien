from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from datetime import date
from ..models import db, ThongBao

thongbao = Blueprint('thongbao', __name__)

@thongbao.route('/gui-thong-bao')
@login_required
def gui_thong_bao():
    thongbaos = ThongBao.query.order_by(ThongBao.NgayGui.desc()).all()
    return render_template('admin/gui_thongbao.html', thongbaos=thongbaos)

@thongbao.route('/thongbao/them', methods=['POST'])
@login_required
def them_thongbao():
    ma = request.form.get('MaTB')
    noidung = request.form.get('NoiDung')
    
    if ThongBao.query.get(ma):
        flash('Mã thông báo đã tồn tại!', 'danger')
    else:
        tb = ThongBao(
            MaTB=ma, 
            NoiDung=noidung, 
            NgayGui=date.today(),
            MaAdmin=current_user.MaAdmin
        )
        db.session.add(tb)
        db.session.commit()
        flash('Gửi thông báo thành công!', 'success')
    return redirect(url_for('thongbao.gui_thong_bao'))

@thongbao.route('/thongbao/xoa/<ma>')
@login_required
def xoa_thongbao(ma):
    tb = ThongBao.query.get_or_404(ma)
    db.session.delete(tb)
    db.session.commit()
    flash('Đã xóa thông báo!', 'success')
    return redirect(url_for('thongbao.gui_thong_bao'))