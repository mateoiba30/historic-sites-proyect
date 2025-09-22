from flask import Blueprint, render_template, request

users_bp = Blueprint(
    "users",
    __name__,
    url_prefix="/users",
    template_folder="../templates/pages/users",
)

@users_bp.route("/")
def index(): 
    """Listar todos los usuarios"""
    return render_template("index.html.jinja")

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
    return "Crear usuario"


@users_bp.route("/update/<int:user_id>", methods=["PATCH", "PUT"])
def update(user_id):
    return f"Actualizar usuario con id {user_id}"


@users_bp.route("/<int:user_id>", methods=["DELETE"])
def destroy(user_id):
    return f"Eliminar usuario con id {user_id}"