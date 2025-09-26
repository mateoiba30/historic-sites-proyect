from flask_wtf.csrf import CSRFProtect

csrf = CSRFProtect()

def csrf_init(app):
    csrf.init_app(app)
