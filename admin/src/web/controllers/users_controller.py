from flask import Blueprint, render_template, request, flash, redirect, url_for, session, g
from src.core.services.users_service import create_user, get_user_by_id, update_user, delete_user, get_user_by_email, get_users_filtered, block_user, restore_user
from src.web.forms.users.create import CreateUserForm
from src.web.forms.users.update import UpdateUserForm
from src.web.forms.users.index import FilterUsersForm
from src.web.decorators.auth_decorators import can, protected_route

users_bp = Blueprint("users", __name__, url_prefix="/users")

TEMPLATE_FOLDER = "/pages/users/"


@users_bp.get("/")
@can('users_index')
def index():
    """Listar todos los usuarios"""

    users_pagination = get_users_filtered(
        email=request.args.get("email"),
        is_blocked=request.args.get("is_blocked", "all"),
        role_id=request.args.get("role_id", "all"),
        order_by=request.args.get("order_by"),
        page=int(request.args.get("page", "1")),
        current_user=g.user,
    )

    args = request.args.to_dict()
    args.pop("page", None)

    return render_template(
        TEMPLATE_FOLDER + "index.html.jinja",
        pagination=users_pagination,
        form=FilterUsersForm(request.args),
        args=args,
    )


@users_bp.get("/<int:user_id>")
@can('users_show')
def show(user_id):
    """Mostrar vista del usuario con id"""
    user = get_user_by_id(user_id)
    
    if user and (user.is_sysadmin and not g.user.is_sysadmin):
        flash("Permisos insuficientes", "danger")
        return redirect(url_for("users.index")) 

    if not user or (not user.is_active and not g.user.is_sysadmin) or (user.is_sysadmin and not g.user.is_sysadmin):
        flash("Usuario no encontrado", "danger")
        return redirect(url_for("users.index"))
    
    
    return render_template(
        TEMPLATE_FOLDER + "show.html.jinja",
        user=user
    )

@users_bp.get("/profile")
@protected_route
def show_profile():
    """Mostrar perfil del usuario actual"""
    
    return render_template(
        TEMPLATE_FOLDER + "show.html.jinja",
        user=g.user
    )


@users_bp.get("/create")
@can('users_create')
def create():
    """Mostrar vista para crear un usuario"""

    return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=CreateUserForm())


@users_bp.get("/edit/<int:user_id>")
@can('users_edit')
def edit(user_id):
    """Mostrar vista para editar usuario con id"""
    user = get_user_by_id(user_id)
    
    if not user or (not user.is_active and not g.user.is_sysadmin):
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

@users_bp.get("/edit/profile")
@protected_route
def edit_profile():
    """Editar perfil del usuario actual"""

    # Crear formulario con datos del usuario
    form = UpdateUserForm(
        user=g.user,
        email=g.user.email,
        first_name=g.user.first_name,
        last_name=g.user.last_name,
        role=g.user.role.name if g.user.role else ""
    )
    
    return render_template(
        TEMPLATE_FOLDER + "edit.html.jinja",
        user=g.user,
        form=form
    )


@users_bp.post("/store")
@can('users_create')
def store():
    """Crear un nuevo usuario"""
    form = CreateUserForm()

    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=form)

    if get_user_by_email(form.email.data):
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


@users_bp.post("/update/<int:user_id>")
@can('users_edit')
def update(user_id):
    """Actualizar un usuario existente"""
    user = get_user_by_id(user_id)
    
    if not user or (not user.is_active and not g.user.is_sysadmin):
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
    result = update_user(user, data)
    
    if result["success"]:
        flash(result["message"], "success")
        return redirect(url_for("users.show", user_id=user_id))
    else:
        flash(result["message"], "danger")
        return redirect(url_for("users.edit", user_id=user_id))


@users_bp.post("/update/profile")
@protected_route
def update_profile():
    """Actualizar un usuario existente"""
    
    form = UpdateUserForm(user=g.user)
    
    if not form.validate_on_submit():
        return render_template(
            TEMPLATE_FOLDER + "edit.html.jinja",
            user=g.user,
            form=form
        )
    
    # Preparar datos para actualización
    data = {
        "email": form.email.data,
        "first_name": form.first_name.data,
        "last_name": form.last_name.data,
        "role_id": form.role.role_obj.id,
        "is_active": g.user.is_active  # Mantener el estado actual
    }
    
    # Solo incluir contraseña si se proporciona
    if form.password.data:
        data["password"] = form.password.data
    
    # Actualizar usuario
    result = update_user(g.user, data)
    
    if result["success"]:
        flash(result["message"], "success")
        return redirect(url_for("users.show_profile"))
    else:
        flash(result["message"], "danger")
        return redirect(url_for("users.edit_profile"))

@users_bp.post("/destroy/<int:user_id>")
@can('users_destroy')
def destroy(user_id):
    """Eliminar usuario (baja lógica)"""
    
    result = delete_user(user_id)
    
    if "eliminado correctamente" in result:
        flash(result, "success")
    else:
        flash(result, "danger")
    
    return redirect(url_for("users.index"))


@users_bp.post("/block/<int:user_id>")
@can('users_block')
def block(user_id):
    result = block_user(user_id, g.user)

    if "blockeado correctamente" in result:
        flash(result, "success")
    else:
        flash(result, "danger")
    
    return redirect(url_for("users.index"))


@users_bp.post("/restore/<int:user_id>")
@can('users_restore')
def restore(user_id):
    """Restaurar un usuario (solo sysadmin)."""
    result = restore_user(user_id, g.user)

    if "restaurado correctamente" in result:
        flash(result, "success")
    else:
        flash(result, "danger")

    return redirect(url_for("users.show", user_id=user_id))



