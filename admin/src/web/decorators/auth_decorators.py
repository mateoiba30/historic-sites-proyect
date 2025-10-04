from functools import wraps
from flask import redirect, url_for, flash

from src.core.services.authentication_service import is_authenticated


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not is_authenticated():
            flash("Debes iniciar sesión", "danger")
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)

    return decorated_function
