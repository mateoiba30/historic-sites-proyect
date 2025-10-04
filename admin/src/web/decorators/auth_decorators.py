from functools import wraps
from flask import redirect, url_for, flash

from src.core.services.authentication_service import is_authenticated, load_session_user


def public_route(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if is_authenticated():
            flash("Debes cerrar sesión para ver esta página", "danger")
            return redirect('/')
        return f(*args, **kwargs)
    return decorated_function


def protected_route(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not is_authenticated():
            flash("Debes iniciar sesión para ver esta página", "danger")
            return redirect(url_for("auth.login"))
        load_session_user()
        return f(*args, **kwargs)
    return decorated_function
