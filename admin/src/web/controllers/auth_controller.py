from flask import Blueprint, render_template, redirect, url_for, flash, session

from src.core.services import authentication_service
from src.web.forms.auth.login import LoginForm
from src.web.decorators.auth_decorators import public_route, protected_route

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

TEMPLATE_FOLDER = '/pages/auth/'


@auth_bp.get("/")
@public_route
def login():
    return render_template(TEMPLATE_FOLDER + "login.html.jinja", form=LoginForm())


@auth_bp.post("/")
@public_route
def login_post():
    form = LoginForm()

    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + "login.html.jinja", form=form)

    ok, msg = authentication_service.login(form.email.data, form.password.data)

    if ok:
        return redirect('/')
    else:
        return render_template(TEMPLATE_FOLDER + "login.html.jinja", form=form, error=msg)


@auth_bp.post("/logout")
@protected_route
def logout():
    authentication_service.logout()
    flash("Has cerrado sesión exitosamente.", "success")
    return redirect(url_for("auth.login"))
