from functools import wraps

from flask import abort, flash, g, redirect, url_for

from src.core.services import auth_service


def public_route(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if auth_service.is_authenticated():
            flash("Debes cerrar sesión para ver esta página", "danger")
            return redirect("/")
        return f(*args, **kwargs)

    return decorated_function


def protected_route(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not auth_service.is_authenticated():
            flash("Debes iniciar sesión para ver esta página", "danger")
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)

    return decorated_function


def can(permission: str):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not auth_service.is_authenticated():
                flash("Debes iniciar sesión para ver esta página", "danger")
                return redirect(url_for("auth.login"))

            if not auth_service.can(g.user, permission):
                return abort(403)

            return f(*args, **kwargs)

        return decorated_function

    return decorator
