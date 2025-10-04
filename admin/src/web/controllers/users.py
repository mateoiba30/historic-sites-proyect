from flask import Blueprint, render_template, request, flash, redirect, url_for
from src.core.services.user_services import create_user, get_all_users, get_user_by_id, update_user, delete_user, get_by_email
from src.web.forms.users.create import CreateUserForm
from src.web.forms.users.update import UpdateUserForm
from src.web.forms.users.index import FilterUsersForm
from src.core.services.user_services import get_by_email, get_users_filtered
from flask import session
from src.web.handlers.auth import login_required

users_bp = Blueprint("users", __name__, url_prefix="/users")

TEMPLATE_FOLDER = "/pages/users/"


@users_bp.route("/")
def index():
    """Listar todos los usuarios"""

    users_pagination = get_users_filtered(
        email=request.args.get("email"),
        is_active=request.args.get("is_active", "all"),
        role_id=request.args.get("role_id", "all"),
        order_by=request.args.get("order_by"),
        page=int(request.args.get("page", "1")),
    )

    args = request.args.to_dict()
    args.pop("page", None)

    return render_template(
        TEMPLATE_FOLDER + "index.html.jinja",
        pagination=users_pagination,
        form=FilterUsersForm(request.args),
        args=args,
    )


@users_bp.route("/<int:user_id>")
def show(user_id):
    """Mostrar vista del usuario con id"""
    user = get_user_by_id(user_id)
    
    if not user:
        flash("Usuario no encontrado", "danger")
        return redirect(url_for("users.index"))
    
    return render_template(
        TEMPLATE_FOLDER + "show.html.jinja",
        user=user
    )


@users_bp.route("/create")
def create():
    """Mostrar vista para crear un usuario"""

    return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=CreateUserForm())


@users_bp.route("/edit/<int:user_id>")
def edit(user_id):
    """Mostrar vista para editar usuario con id"""
    user = get_user_by_id(user_id)
    
    if not user:
        flash("Usuario no encontrado", "danger")
        return redirect(url_for("users.index"))
    
    # Crear formulario con datos del usuario
    form = UpdateUserForm(
        user=user,
        email=user.email,
        first_name=user.first_name,
        last_name=user.last_name,
        role=user.role.name if user.role else ""
    )
    
    return render_template(
        TEMPLATE_FOLDER + "edit.html.jinja",
        user=user,
        form=form
    )


@users_bp.route("/store", methods=["POST"])
def store():
    """Crear un nuevo usuario"""
    form = CreateUserForm()

    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=form)

    if get_by_email(form.email.data):
        flash("Este email ya existe", "danger")
        return redirect(url_for("users.create"))
    create_user(
        {
            "email": form.email.data,
            "first_name": form.first_name.data,
            "last_name": form.last_name.data,
            "password": form.password.data,
            "role_id": form.role.role_obj.id,
        }
    )

    flash("Usuario creado con éxito", "success")
    return redirect(url_for("users.create"))


@users_bp.route("/update/<int:user_id>", methods=["POST"])
def update(user_id):
    """Actualizar un usuario existente, Nicoten was here"""
    user = get_user_by_id(user_id)
    
    if not user:
        flash("Usuario no encontrado", "danger")
        return redirect(url_for("users.index"))
    
    form = UpdateUserForm(user=user)
    
    if not form.validate_on_submit():
        return render_template(
            TEMPLATE_FOLDER + "edit.html.jinja",
            user=user,
            form=form
        )
    
    # Preparar datos para actualización
    data = {
        "email": form.email.data,
        "first_name": form.first_name.data,
        "last_name": form.last_name.data,
        "role_id": form.role.role_obj.id,
        "is_active": user.is_active  # Mantener el estado actual
    }
    
    # Solo incluir contraseña si se proporciona
    if form.password.data:
        data["password"] = form.password.data
    
    # Actualizar usuario
    result = update_user(user_id, data)
    
    if result["success"]:
        flash(result["message"], "success")
        return redirect(url_for("users.show", user_id=user_id))
    else:
        flash(result["message"], "danger")
        return redirect(url_for("users.edit", user_id=user_id))


@users_bp.route("/destroy/<int:user_id>", methods=["POST"])
def destroy(user_id):
    """Eliminar usuario (baja lógica)"""
    # TODO: Obtener usuario actual de la sesión cuando esté implementado
    current_user = get_by_email(session["user"])
    
    result = delete_user(current_user, user_id)
    
    if "eliminado correctamente" in result:
        flash(result, "success")
    else:
        flash(result, "danger")
    
    return redirect(url_for("users.index"))
