from flask import Blueprint, render_template, request
from src.core.services.user_services import create_user, get_all_users

users_bp = Blueprint(
    "users",
    __name__,
    url_prefix="/users",
    template_folder="../templates/pages/users",
)


@users_bp.route("/")
def index():
    users = get_all_users()
    """Listar todos los usuarios"""
    return render_template("index.html.jinja", users=users)


@users_bp.route("/<int:user_id>")
def show(user_id):
    """Mostrar vista del usuario con id"""
    return render_template("show.html.jinja")


@users_bp.route("/create")
def create():
    """Mostrar vista para crear un usuario"""
    return render_template("create.html.jinja")


@users_bp.route("/edit/<int:user_id>")
def edit(user_id):
    """Mostrar vista para editar usuario con id"""
    return render_template("edit.html.jinja")


@users_bp.route("/store", methods=["POST"])
def store():
    """Crear un nuevo usuario"""
    # Extraer datos del formulario
    email = request.form.get("email")
    first_name = request.form.get("name")
    last_name = request.form.get("last-name")
    password = request.form.get("password")
    role = request.form.get("role")

    if email == None or first_name == None or last_name == None or password == None:
        return {
            "success": False,
            "message": "Todos los campos son requeridos",
        }

    # Procesar el rol
    if role == None:
        role = 1
    elif role == "admin":
        role = 2
    elif role == "editor":
        role = 3

    # Crear diccionario con los datos del usuario
    user_data = {
        "email": email,
        "first_name": first_name,
        "last_name": last_name,
        "password": password,
        "role_id": role,
    }

    # Crear el usuario
    response = create_user(user_data)
    return response


@users_bp.route("/update/<int:user_id>", methods=["PATCH", "PUT"])
def update(user_id):
    return f"Actualizar usuario con id {user_id}"


@users_bp.route("/<int:user_id>", methods=["DELETE"])
def destroy(user_id):
    return f"Eliminar usuario con id {user_id}"
