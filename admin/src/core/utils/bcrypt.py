from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()


def bcrypt_init_app(app):
    bcrypt.init_app(app)
