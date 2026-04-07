from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Khởi tạo extensions
db = SQLAlchemy()
login_manager = LoginManager()


def create_app():
    app = Flask(__name__)

    # === ĐẶT CONFIG TRƯỚC KHI INIT DB ===
    app.config['SECRET_KEY'] = 'HeThongQuanLySinhVien2026_SecretKeyRatDaiVaAnToan123'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/he_thong_quan_ly_sinh_vien'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {'pool_recycle': 280}

    # Khởi tạo extensions với app
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = "info"

    # Đăng ký Blueprints
    from .routes.auth import auth
    from .routes.cms import cms
    from .routes.xet_tuyen import xettuyen
    from .routes.diem_so import diem
    from .routes.thong_bao import thongbao

    app.register_blueprint(auth, url_prefix='/auth')
    app.register_blueprint(cms, url_prefix='/admin')
    app.register_blueprint(xettuyen, url_prefix='/admin')
    app.register_blueprint(diem, url_prefix='/admin')
    app.register_blueprint(thongbao, url_prefix='/admin')

    @login_manager.user_loader
    def load_user(ma_admin):
        from .models import QuanTri
        return QuanTri.query.get(ma_admin)

    return app