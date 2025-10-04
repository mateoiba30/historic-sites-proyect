from flask import Blueprint, render_template, request, redirect, url_for, flash

from core.services.authentication_service import is_authenticated
from src.core.services.authentication_service import validate_user
from flask import session

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

TEMPLATE_FOLDER = '/pages/auth/'

@auth_bp.get("/")
def login():
    if is_authenticated():
        return redirect('/')
    return render_template(TEMPLATE_FOLDER + "login.html.jinja")


@auth_bp.post("/")
def login_post():
    email = request.form.get("email")
    password = request.form.get("password")

    if validate_user(email, password):
        # Si el auth es exitoso, redirigir a otra página
        session["user"] = email
        return redirect('/')
    else:
        # Si falla, mostrar error
        error = "Usuario o contraseña incorrectos"
        return render_template(TEMPLATE_FOLDER + "login.html.jinja", error=error)


@auth_bp.route("/logout")
def logout():
    if session.get("user"):
        session.pop("user")
        session.clear()
        flash("Has cerrado sesión exitosamente.", "success")
    else:
        flash("No hay una sesión activa.", "warning")
    return redirect(url_for("auth.login"))
