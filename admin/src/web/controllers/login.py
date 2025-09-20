from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from src.core.services.login import validate_user, create_user
from flask import session, jsonify

login_bp = Blueprint(
    "login",
    __name__,
    url_prefix="/login",
    template_folder="../templates/pages/login",
)


@login_bp.route("/")
def login_page():
    # Si ya está autenticado, redirigir al home
    return render_template("login.html")


@login_bp.route("/", methods=["POST"])
def login_post():
    username = request.form.get("username")
    password = request.form.get("password")

    if validate_user(username, password):
        # Si el login es exitoso, redirigir a otra página
        session["user_id"] = username
        session["authenticated"] = True
        session.permanent = True  # 🔑 habilita la expiración configurada
        return redirect(url_for("home"))  # O la ruta que tengas para home
    else:
        # Si falla, mostrar error
        error = "Usuario o contraseña incorrectos"
        return render_template("login.html", error=error)


# Este metodo no hay que prestarle atencion


@login_bp.route("/fake-create-user", methods=["POST"])
def login_create():
    username = request.form.get("username")
    password = request.form.get("password")

    if not validate_user(username, password):
        create_user(username, password)
        print("usuario creado")
        return
    else:
        # Si falla, mostrar error
        error = "Usuario o contraseña incorrectos"
        return render_template("login.html", error=error)


@login_bp.route("/fake-create-user")
def login_create_show():
    return render_template("login_create.html")


@login_bp.route("/check", methods=["GET"])
def check_session():
    """
    Endpoint para verificar si la cookie de sesión es válida.
    Devuelve el user_id si la sesión sigue activa.
    """
    if session.get("authenticated"):
        return jsonify({"authenticated": True, "user_id": session.get("user_id")}), 200
    return jsonify({"authenticated": False}), 401
