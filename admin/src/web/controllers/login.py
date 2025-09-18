from flask import Blueprint, render_template, request, redirect, url_for

login_bp = Blueprint("login", __name__, url_prefix="/login")


@login_bp.route("/")
def login_page():
    return render_template("login/login.html")


@login_bp.route("/", methods=["POST"])
def login_post():
    username = request.form.get("username")
    password = request.form.get("password")
    
    # Aquí puedes agregar tu lógica de autenticación
    if username and password:
        # Si el login es exitoso, redirigir a otra página
        return redirect(url_for("home"))  # O la ruta que tengas para home
    else:
        # Si falla, mostrar error
        error = "Usuario o contraseña incorrectos"
        return render_template("login/login.html", error=error)