from flask import Blueprint, flash, redirect, render_template, session, url_for

from src.core.services import auth_service
from src.core.utils.logging_config import get_logger
from src.web.decorators.auth_decorators import protected_route, public_route
from src.web.forms.auth.login import LoginForm

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

TEMPLATE_FOLDER = "/pages/auth/"

logger = get_logger(__name__)


@auth_bp.get("/")
@public_route
def login():
    return render_template(TEMPLATE_FOLDER + "login.html.jinja", form=LoginForm())


@auth_bp.post("/")
@public_route
def login_post():
    form = LoginForm()

    if not form.validate_on_submit():
        logger.warning(f"Intento de login con datos inválidos desde {form.email.data}")
        return render_template(TEMPLATE_FOLDER + "login.html.jinja", form=form)

    logger.info(f"Intento de login para usuario: {form.email.data}")
    ok, msg = auth_service.login(form.email.data, form.password.data)

    if ok:
        logger.info(f"Login exitoso para usuario: {form.email.data}")
        return redirect("/")
    logger.warning(f"Login fallido para usuario: {form.email.data} - Razón: {msg}")
    return render_template(
        TEMPLATE_FOLDER + "login.html.jinja", form=form, error=msg
    )


@auth_bp.post("/logout")
@protected_route
def logout():
    user_email = session.get("user_email", "Usuario desconocido")
    logger.info(f"Usuario {user_email} cerrando sesión")
    auth_service.logout()
    flash("Has cerrado sesión exitosamente.", "success")
    return redirect(url_for("auth.login"))
