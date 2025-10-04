from flask import Blueprint, render_template, request, redirect, url_for, flash, session

from src.core.services.authentication_service import is_authenticated, validate_user
from src.web.forms.auth.login import LoginForm

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

TEMPLATE_FOLDER = '/pages/auth/'

@auth_bp.get("/")
def login():
    if is_authenticated():
        return redirect('/')
    return render_template(TEMPLATE_FOLDER + "login.html.jinja", form=LoginForm())


@auth_bp.post("/")
def login_post():
    form = LoginForm()

    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + "login.html.jinja", form=form)

    if validate_user(form.email.data, form.password.data):
        # Si el auth es exitoso, redirigir a otra página
        session["user"] = form.email.data
        return redirect('/')
    else:
        # Si falla, mostrar error
        error = "Usuario o contraseña incorrectos"
        return render_template(TEMPLATE_FOLDER + "login.html.jinja", form=form, error=error)


@auth_bp.route("/logout")
def logout():
    if session.get("user"):
        session.pop("user")
        session.clear()
        flash("Has cerrado sesión exitosamente.", "success")
    else:
        flash("No hay una sesión activa.", "warning")
    return redirect(url_for("auth.login"))
