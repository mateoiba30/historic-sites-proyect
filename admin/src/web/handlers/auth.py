from functools import wraps
from flask import session, redirect, url_for


def is_authenticated(session):
    return session.get("user") is not None


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not is_authenticated(session):
            return redirect(url_for("login.login_page"))
        return f(*args, **kwargs)

    return decorated_function
