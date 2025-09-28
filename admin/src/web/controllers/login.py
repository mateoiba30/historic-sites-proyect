from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from src.core.services.login import validate_user
from src.core.services.user_services import get_id_by_email
from flask import session, jsonify
from src.web.handlers.auth import login_required

login_bp = Blueprint(
    "login",
    __name__,
    url_prefix="/login",
    template_folder="../templates/pages/login",
)


@login_bp.route("/")
def login_page():
    # Si ya está autenticado, redirigir al home
    if session.get("user"):
        flash("Ya has iniciado sesión.", "info")
        return redirect(url_for("home"))
    return render_template("login.html")


@login_bp.route("/", methods=["POST"])
def login_post():
    email = request.form.get("email")
    password = request.form.get("password")

    if validate_user(email, password):
        # Si el login es exitoso, redirigir a otra página
        session["user"] = email
        return redirect(url_for("home"))  # O la ruta que tengas para home
    else:
        # Si falla, mostrar error
        error = "Usuario o contraseña incorrectos"
        return render_template("login.html", error=error)


@login_bp.route("/check", methods=["GET"])
def check_session():
    """
    Endpoint para verificar si la cookie de sesión es válida.
    Devuelve el user_id si la sesión sigue activa.
    """
    if session.get("user"):
        return jsonify({"authenticated": True, "user_id": session.get("user")}), 200
    return jsonify({"authenticated": False}), 401


@login_bp.route("/logout")
def logout():
    if session.get("user"):
        session.pop("user")
        session.clear()
        flash("Has cerrado sesión exitosamente.", "success")
    else:
        flash("No hay una sesión activa.", "warning")
    return redirect(url_for("login.login_page"))
