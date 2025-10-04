from flask import Blueprint, render_template, request, redirect, url_for, flash
from src.core.services.login import validate_user
from flask import session

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth",
    template_folder="../templates/pages/auth",
)


@auth_bp.get("/")
def login():
    # Si ya está autenticado, redirigir al home
    if session.get("user"):
        flash("Ya has iniciado sesión.", "info")
        return redirect('/')
    return render_template("auth.html")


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
        return render_template("auth.html", error=error)


@auth_bp.route("/logout")
def logout():
    if session.get("user"):
        session.pop("user")
        session.clear()
        flash("Has cerrado sesión exitosamente.", "success")
    else:
        flash("No hay una sesión activa.", "warning")
    return redirect(url_for("auth.login"))
