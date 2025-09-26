from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()


def bcrypt_init(app):
    bcrypt.init_app(app)
