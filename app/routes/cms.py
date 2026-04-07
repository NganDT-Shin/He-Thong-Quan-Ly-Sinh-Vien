from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from ..models import db, Khoa, Nganh, Lop, MonHoc, SinhVien, HsoXettuyen

cms = Blueprint('cms', __name__)

@cms.route('/dashboard')
@login_required
def dashboard():
    stats = {
        'sinh_vien': SinhVien.query.count(),
        'khoa': Khoa.query.count(),
        'nganh': Nganh.query.count(),
        'lop': Lop.query.count(),
        'mon_hoc': MonHoc.query.count(),
        'ho_so': HsoXettuyen.query.count(),
    }
    return render_template('admin/dashboard.html', stats=stats)

@cms.route('/quan-ly-khoa-nganh-lop')
@login_required
def quan_ly_khoa_nganh_lop():
    khoas = Khoa.query.all()
    nganhs = Nganh.query.all()
    lops = Lop.query.all()
    return render_template('admin/quan_ly_khoa_nganh_lop.html', 
                           khoas=khoas, nganhs=nganhs, lops=lops)

# ==================== KHOA ====================
@cms.route('/khoa/them', methods=['POST'])
@login_required
def them_khoa():
    ma = request.form.get('MaKhoa')
    ten = request.form.get('TenKhoa')
    if Khoa.query.get(ma):
        flash('Mã khoa đã tồn tại!', 'danger')
    else:
        khoa = Khoa(MaKhoa=ma, TenKhoa=ten)
        db.session.add(khoa)
        db.session.commit()
        flash('Thêm khoa thành công!', 'success')
    return redirect(url_for('cms.quan_ly_khoa_nganh_lop'))

@cms.route('/khoa/xoa/<ma>')
@login_required
def xoa_khoa(ma):
    khoa = Khoa.query.get_or_404(ma)
    if khoa.nganhs:
        flash('Không thể xóa khoa đang có ngành!', 'danger')
    else:
        db.session.delete(khoa)
        db.session.commit()
        flash('Đã xóa khoa!', 'success')
    return redirect(url_for('cms.quan_ly_khoa_nganh_lop'))

# ==================== NGÀNH ====================
@cms.route('/nganh/them', methods=['POST'])
@login_required
def them_nganh():
    ma = request.form.get('MaNganh')
    ten = request.form.get('TenNganh')
    ma_khoa = request.form.get('MaKhoa')
    if Nganh.query.get(ma):
        flash('Mã ngành đã tồn tại!', 'danger')
    else:
        nganh = Nganh(MaNganh=ma, TenNganh=ten, MaKhoa=ma_khoa)
        db.session.add(nganh)
        db.session.commit()
        flash('Thêm ngành thành công!', 'success')
    return redirect(url_for('cms.quan_ly_khoa_nganh_lop'))

@cms.route('/nganh/xoa/<ma>')
@login_required
def xoa_nganh(ma):
    nganh = Nganh.query.get_or_404(ma)
    if nganh.lops:
        flash('Không thể xóa ngành đang có lớp!', 'danger')
    else:
        db.session.delete(nganh)
        db.session.commit()
        flash('Đã xóa ngành!', 'success')
    return redirect(url_for('cms.quan_ly_khoa_nganh_lop'))

# ==================== LỚP ====================
@cms.route('/lop/them', methods=['POST'])
@login_required
def them_lop():
    ma = request.form.get('MaLop')
    ten = request.form.get('TenLop')
    ma_nganh = request.form.get('MaNganh')
    if Lop.query.get(ma):
        flash('Mã lớp đã tồn tại!', 'danger')
    else:
        lop = Lop(MaLop=ma, TenLop=ten, MaNganh=ma_nganh)
        db.session.add(lop)
        db.session.commit()
        flash('Thêm lớp thành công!', 'success')
    return redirect(url_for('cms.quan_ly_khoa_nganh_lop'))

@cms.route('/lop/xoa/<ma>')
@login_required
def xoa_lop(ma):
    lop = Lop.query.get_or_404(ma)
    if lop.sinhviens:
        flash('Không thể xóa lớp đang có sinh viên!', 'danger')
    else:
        db.session.delete(lop)
        db.session.commit()
        flash('Đã xóa lớp!', 'success')
    return redirect(url_for('cms.quan_ly_khoa_nganh_lop'))

@cms.route('/quan-ly-monhoc')
@login_required
def quan_ly_monhoc():
    monhocs = MonHoc.query.all()
    return render_template('admin/quan_ly_monhoc.html', monhocs=monhocs)

@cms.route('/monhoc/them', methods=['POST'])
@login_required
def them_monhoc():
    ma = request.form.get('MaMH')
    ten = request.form.get('TenMH')
    sotc = request.form.get('SoTinChi')
    if MonHoc.query.get(ma):
        flash('Mã môn học đã tồn tại!', 'danger')
    else:
        mh = MonHoc(MaMH=ma, TenMH=ten, SoTinChi=int(sotc))
        db.session.add(mh)
        db.session.commit()
        flash('Thêm môn học thành công!', 'success')
    return redirect(url_for('cms.quan_ly_monhoc'))

@cms.route('/monhoc/xoa/<ma>')
@login_required
def xoa_monhoc(ma):
    mh = MonHoc.query.get_or_404(ma)
    db.session.delete(mh)
    db.session.commit()
    flash('Đã xóa môn học!', 'success')
    return redirect(url_for('cms.quan_ly_monhoc'))