from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from ..models import db, SinhVien, MonHoc, KetQuaHocTap

diem = Blueprint('diem', __name__)

@diem.route('/quan-ly-diem')
@login_required
def quan_ly_diem():
    sinhviens = SinhVien.query.all()
    monhocs = MonHoc.query.all()
    # Lấy tất cả kết quả học tập
    ketquas = db.session.query(KetQuaHocTap, SinhVien, MonHoc)\
        .join(SinhVien, KetQuaHocTap.MaSV == SinhVien.MaSV)\
        .join(MonHoc, KetQuaHocTap.MaMH == MonHoc.MaMH)\
        .all()
    return render_template('admin/quan_ly_diem.html', 
                           sinhviens=sinhviens, monhocs=monhocs, ketquas=ketquas)

@diem.route('/diem/them', methods=['POST'])
@login_required
def them_diem():
    ma_sv = request.form.get('MaSV')
    ma_mh = request.form.get('MaMH')
    diem_so = request.form.get('Diem')
    
    # Kiểm tra đã có điểm chưa
    existing = KetQuaHocTap.query.filter_by(MaSV=ma_sv, MaMH=ma_mh).first()
    if existing:
        flash('Sinh viên này đã có điểm môn học này! Hãy sửa thay vì thêm mới.', 'warning')
    else:
        kq = KetQuaHocTap(MaSV=ma_sv, MaMH=ma_mh, Diem=float(diem_so))
        db.session.add(kq)
        db.session.commit()
        flash('Thêm điểm thành công!', 'success')
    return redirect(url_for('diem.quan_ly_diem'))

@diem.route('/diem/sua', methods=['POST'])
@login_required
def sua_diem():
    ma_sv = request.form.get('MaSV')
    ma_mh = request.form.get('MaMH')
    diem_so = request.form.get('Diem')
    
    kq = KetQuaHocTap.query.filter_by(MaSV=ma_sv, MaMH=ma_mh).first()
    if kq:
        kq.Diem = float(diem_so)
        db.session.commit()
        flash('Cập nhật điểm thành công!', 'success')
    else:
        flash('Không tìm thấy bản ghi điểm!', 'danger')
    return redirect(url_for('diem.quan_ly_diem'))

@diem.route('/diem/xoa/<ma_sv>/<ma_mh>')
@login_required
def xoa_diem(ma_sv, ma_mh):
    kq = KetQuaHocTap.query.filter_by(MaSV=ma_sv, MaMH=ma_mh).first_or_404()
    db.session.delete(kq)
    db.session.commit()
    flash('Đã xóa điểm!', 'success')
    return redirect(url_for('diem.quan_ly_diem'))