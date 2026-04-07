"""
Script để khởi tạo database và tạo tài khoản admin mẫu.
Chạy: python init_db.py
"""
from app import create_app, db
from app.models import QuanTri, Khoa, Nganh, Lop, MonHoc

app = create_app()

with app.app_context():
    # Tạo tất cả các bảng
    db.create_all()
    print("✅ Đã tạo các bảng trong database!")

    # Kiểm tra và tạo admin mẫu nếu chưa có
    admin = QuanTri.query.filter_by(MaQT='admin').first()
    if not admin:
        admin = QuanTri(
            MaQT='admin',
            TenQT='Administrator',
            Quyen='admin'
        )
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("✅ Đã tạo tài khoản admin:")
        print("   - Mã QT: admin")
        print("   - Mật khẩu: admin123")
    else:
        print("ℹ️  Tài khoản admin đã tồn tại")

    # Tạo dữ liệu mẫu nếu chưa có
    if Khoa.query.count() == 0:
        khoa1 = Khoa(MaKhoa='CNTT', TenKhoa='Công nghệ Thông tin')
        khoa2 = Khoa(MaKhoa='DTVT', TenKhoa='Điện tử Viễn thông')
        db.session.add_all([khoa1, khoa2])
        db.session.commit()
        print("✅ Đã tạo dữ liệu mẫu Khoa")

    if Nganh.query.count() == 0:
        nganh1 = Nganh(MaNganh='HTTT', TenNganh='Hệ thống Thông tin', MaKhoa='CNTT')
        nganh2 = Nganh(MaNganh='KHMT', TenNganh='Khoa học Máy tính', MaKhoa='CNTT')
        db.session.add_all([nganh1, nganh2])
        db.session.commit()
        print("✅ Đã tạo dữ liệu mẫu Ngành")

    if Lop.query.count() == 0:
        lop1 = Lop(MaLop='HTTT2024', TenLop='HTTT Khóa 2024', MaNganh='HTTT')
        lop2 = Lop(MaLop='KHMT2024', TenLop='KHMT Khóa 2024', MaNganh='KHMT')
        db.session.add_all([lop1, lop2])
        db.session.commit()
        print("✅ Đã tạo dữ liệu mẫu Lớp")

    if MonHoc.query.count() == 0:
        mh1 = MonHoc(MaMH='CSDL', TenMH='Cơ sở dữ liệu nâng cao', SoTinChi=3)
        mh2 = MonHoc(MaMH='AI', TenMH='Trí tuệ nhân tạo', SoTinChi=3)
        mh3 = MonHoc(MaMH='ML', TenMH='Machine Learning', SoTinChi=3)
        db.session.add_all([mh1, mh2, mh3])
        db.session.commit()
        print("✅ Đã tạo dữ liệu mẫu Môn học")

    print("\n🎉 Khởi tạo database hoàn tất!")
    print("👉 Chạy: python run.py")
    print("👉 Truy cập: http://127.0.0.1:5000/auth/login")
