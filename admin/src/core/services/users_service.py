from typing import Optional, List
from flask import g, current_app
from src.core.utils.bcrypt import bcrypt
from src.core.utils.db import db
from src.core.models.users import User
from src.core.models.roles import Role
from src.core.models.site_events import SiteEvent


def get_user_by_email(email: str) -> Optional[User]:
    return db.session.query(User).filter_by(email=email).first()


def get_user_by_id(user_id: int) -> Optional[User]:
    """Obtener un usuario por su ID"""
    return db.session.query(User).filter_by(id=user_id).first()


def get_id_by_email(email: str) -> Optional[int]:
    return get_user_by_email(email).id


def get_users_ids_by_site_id(site_id: int):
    return (
        db.session.query(User)
        .join(SiteEvent)
        .filter(SiteEvent.site_id == site_id)
        .distinct()
        .all()
    )


def get_users_filtered(
    current_user: User,
    email: str = "",
    is_blocked: str = "",
    role_id: str = "",
    order_by: str = "",
    page: int = 1,
) -> List[User]:
    """Obtener usuarios filtrados por parámetros dados"""

    query = None
    if current_user.is_sysadmin:
        query = db.session.query(User)
    else:
        query = db.session.query(User).filter_by(is_active=True, is_sysadmin=False)

    if email:
        query = query.filter(User.email.ilike(f"%{email}%"))
    if is_blocked == "true":
        query = query.filter_by(is_blocked=True)
    elif is_blocked == "false":
        query = query.filter_by(is_blocked=False)
    if role_id and role_id != "all":
        query = query.filter_by(role_id=role_id)
    if order_by == "created_at:desc":
        query = query.order_by(User.created_at.desc())
    elif order_by == "created_at:asc":
        query = query.order_by(User.created_at.asc())

    users = query.paginate(
        page=page, per_page=current_app.config.get("PAGINATION_SIZE", 24)
    )
    return users


# TODO: Poner current user después
def create_user(data):
    """Función para crear usuario"""
    if get_user_by_email(data["email"]):
        return {
            "success": False,
            "message": f"El email '{data.get('email')}' ya está registrado",
        }

    data["password"] = bcrypt.generate_password_hash(data["password"]).decode("utf-8")

    user = User(
        **data
    )  # Desempaqueta un diccionario y lo pasa como argumentos nombrados
    db.session.add(user)
    db.session.commit()
    return {
        "success": True,
        "message": f"Usuario '{user.first_name} {user.last_name}' creado correctamente",
    }


def update_user(user, data):
    """Actualizar un usuario existente"""
    from src.core.services.auth_service import can

    # Verificar unicidad del email solo si cambió
    if data.get("email") != user.email and get_user_by_email(data["email"]):
        return {
            "success": False,
            "message": f"El email '{data.get('email')}' ya está registrado",
        }

    # Actualizar campos
    user.email = data.get("email", user.email)
    user.first_name = data.get("first_name", user.first_name)
    user.last_name = data.get("last_name", user.last_name)
    user.is_active = data.get("is_active", user.is_active)

    # Actualizar rol si se proporciona
    if data.get("role_id") and can(g.user, "users_edit"):
        user.role_id = data["role_id"]

    # Actualizar contraseña solo si se proporciona
    if data.get("password"):
        user.password = bcrypt.generate_password_hash(data["password"]).decode("utf-8")

    db.session.commit()
    return {
        "success": True,
        "message": f"Usuario '{user.first_name} {user.last_name}' actualizado correctamente",
    }


# Función para eliminar usuario
def delete_user(user_id):
    user = get_user_by_id(user_id)

    # verificamos existencia del usuario:
    if not user:
        return f"Usuario con id {user_id} no encontrado"

    # evitamos borrar admins:
    if user.is_sysadmin:
        return "No se puede eliminar un administrador"

    # Baja lógica - marcar como eliminado:
    user.is_active = False
    db.session.commit()

    return f"Usuario '{user.first_name} {user.last_name}' eliminado correctamente"


# Función para bloquear usuarios
def block_user(user_id, current_user):
    user = get_user_by_id(user_id)

    print("el user que quiere bloquear ES SYSADMIN", current_user.is_sysadmin)
    # verificamos existencia del usuario:
    if not user:
        return False

    if user.is_sysadmin:
        return False

    if not current_user.is_sysadmin:
        # si no soy sysadmin (es decir, soy admin o menos)
        if user.role.name == "admin":
            print("----------------------- ENTRO")
            return None
        # Continúa la ejecución si no es admin
        pass
    #
    is_blocked = user.is_blocked
    if is_blocked == True:
        user.is_blocked = False
    else:
        user.is_blocked = True

    db.session.commit()

    return user.is_blocked


def restore_user(user_id: int, current_user: User) -> str:
    """Restaurar (reactivar) un usuario inactivo. Solo sysadmin puede restaurar."""
    user = get_user_by_id(user_id)

    if not user:
        return f"Usuario con id {user_id} no encontrado"

    if user.is_active:
        return f"El usuario '{user.first_name} {user.last_name}' ya está activo"

    if not current_user.is_sysadmin:
        return "No se puede restaurar un usuario: requiere permisos de sysadmin"

    user.is_active = True
    db.session.commit()

    return f"Usuario '{user.first_name} {user.last_name}' restaurado correctamente"


def create_public_user(email: str, first_name: str, last_name: str):
    new_user = User(
        email=email,
        first_name=first_name,
        last_name=last_name,
        role=db.session.query(Role).filter_by(name="public_user").first(),
    )
    db.session.add(new_user)
    db.session.commit()
    return new_user
