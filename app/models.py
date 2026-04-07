from . import db
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


# ====================== QUẢN TRỊ VIÊN ======================
class QuanTri(db.Model, UserMixin):
    __tablename__ = 'quantri'

    MaAdmin = db.Column(db.String(4), primary_key=True)
    TenDN = db.Column(db.String(20), nullable=False)
    MatKhau = db.Column(db.String(255), nullable=False)

    def get_id(self):
        return self.MaAdmin

    @property
    def TenQT(self):
        return self.TenDN
    
    @property
    def Quyen(self):
        return 'admin'

    def set_password(self, password):
        self.MatKhau = generate_password_hash(password)

    def check_password(self, password):
        # Hỗ trợ cả plain text và hashed password
        if self.MatKhau.startswith(('scrypt:', 'pbkdf2:')):
            return check_password_hash(self.MatKhau, password)
        else:
            # Plain text (cho dev, không dùng production)
            return self.MatKhau == password


# ====================== ĐÀO TẠO ======================
class Khoa(db.Model):
    __tablename__ = 'khoa'
    MaKhoa = db.Column(db.String(2), primary_key=True)
    TenKhoa = db.Column(db.String(100), nullable=False)
    
    nganhs = db.relationship('Nganh', backref='khoa', lazy=True)


class Nganh(db.Model):
    __tablename__ = 'nganh'
    MaNganh = db.Column(db.String(4), primary_key=True)
    TenNganh = db.Column(db.String(100), nullable=False)
    MaKhoa = db.Column(db.String(2), db.ForeignKey('khoa.MaKhoa'))
    
    lops = db.relationship('Lop', backref='nganh', lazy=True)


class Lop(db.Model):
    __tablename__ = 'lop'
    MaLop = db.Column(db.String(11), primary_key=True)
    TenLop = db.Column(db.String(100), nullable=False)
    MaNganh = db.Column(db.String(4), db.ForeignKey('nganh.MaNganh'))
    
    sinhviens = db.relationship('SinhVien', backref='lop', lazy=True)


class MonHoc(db.Model):
    __tablename__ = 'monhoc'
    MaMH = db.Column(db.String(7), primary_key=True)
    TenMH = db.Column(db.String(100), nullable=False)
    SoTinChi = db.Column(db.Integer, nullable=False)


# ====================== SINH VIÊN ======================
class SinhVien(db.Model):
    __tablename__ = 'sinhvien'
    MaSV = db.Column(db.String(10), primary_key=True)
    HoTen = db.Column(db.String(100), nullable=False)
    NgaySinh = db.Column(db.Date)
    Email = db.Column(db.String(100))
    MatKhau = db.Column(db.String(255), nullable=False)
    MaLop = db.Column(db.String(11), db.ForeignKey('lop.MaLop'))
    MaHSO = db.Column(db.String(5), db.ForeignKey('hso_xettuyen.MaHSO'))
    
    ketquas = db.relationship('KetQuaHocTap', backref='sinhvien', lazy=True)


# ====================== XÉT TUYỂN ======================
class HsoXettuyen(db.Model):
    __tablename__ = 'hso_xettuyen'
    MaHSO = db.Column(db.String(5), primary_key=True)
    MaTK = db.Column(db.String(4))
    HoTen = db.Column(db.String(100), nullable=False)
    CCCD = db.Column(db.String(10))
    SDT = db.Column(db.String(10))


# ====================== KẾT QUẢ HỌC TẬP (ĐIỂM) ======================
class KetQuaHocTap(db.Model):
    __tablename__ = 'kq_hoctap'
    MaSV = db.Column(db.String(10), db.ForeignKey('sinhvien.MaSV'), primary_key=True)
    MaMH = db.Column(db.String(7), db.ForeignKey('monhoc.MaMH'), primary_key=True)
    Diem = db.Column(db.Numeric(4, 2))


# ====================== THÔNG BÁO ======================
class ThongBao(db.Model):
    __tablename__ = 'thongbao'
    MaTB = db.Column(db.String(100), primary_key=True)
    NoiDung = db.Column(db.String(100), nullable=False)
    NgayGui = db.Column(db.Date, default=datetime.utcnow)
    MaAdmin = db.Column(db.String(4), db.ForeignKey('quantri.MaAdmin'))