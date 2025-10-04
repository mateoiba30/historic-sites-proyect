import logging
from src.core.utils.db import db
from src.core.models.users import User
from src.core.models.roles import Role
from src.core.models.permissions import Permission
from src.core.models.permissions_roles import permissions_roles
from src.core.services.authorization_service import can
from typing import Optional, List
from src.core.utils.helpers import convert_users_to_dict

# Configurar logging
logging.basicConfig(filename="app.log", level=logging.INFO)


def get_by_email(email: str) -> Optional[User]:
    return db.session.query(User).filter_by(email=email, is_deleted=False).first()


def get_user_by_id(user_id: int) -> Optional[User]:
    """Obtener un usuario por su ID"""
    return db.session.query(User).filter_by(id=user_id, is_deleted=False).first()


def get_id_by_email(email: str) -> Optional[int]:
    return db.session.query(User).filter_by(email=email).first().id


def get_users_filtered(
    email: str = "",
    is_active: str = "",
    role_id: str = "",
    order_by: str = "",
    page: int = 1,
) -> List[User]:
    """Obtener usuarios filtrados por parámetros dados"""

    query = db.session.query(User).filter(User.is_deleted == False)
    if email:
        query = query.filter(User.email.ilike(f"%{email}%"))
    if is_active == "true":
        query = query.filter_by(is_active=True)
    elif is_active == "false":
        query = query.filter_by(is_active=False)
    if role_id and role_id != "all":
        query = query.filter_by(role_id=role_id)
    if order_by == "created_at:desc":
        query = query.order_by(User.created_at.desc())
    elif order_by == "created_at:asc":
        query = query.order_by(User.created_at.asc())

    users = query.paginate(page=page, per_page=24)
    return users


def get_all_users() -> Optional[List[dict]]:
    """Obtener todos los usuarios como diccionarios para Jinja"""
    users = db.session.query(User).filter(User.is_deleted == False).limit(24).all()

    users = convert_users_to_dict(users)
    return users


def assign_role(user, role_name, current_user):
    """Función para asignar o modificar el rol de un usuario"""
    # Solo alguien con permiso específico puede asignar roles
    if not can(current_user, "user_update"):
        logging.warning(
            "%s %s intentó asignar rol '%s' a %s %s sin permiso",
            current_user.first_name,
            current_user.last_name,
            role_name,
            user.first_name,
            user.last_name,
        )
        raise PermissionError("No tiene permisos para asignar roles")
    role = Role.query.filter_by(name=role_name).first()
    if not role:
        logging.error(
            "El rol '%s' no existe (solicitado por %s %s)",
            role_name,
            current_user.first_name,
            current_user.last_name,
        )
        raise ValueError(f"El rol '{role_name}' no existe")
    user.role = role
    db.session.commit()
    logging.info(
        "El usuario %s %s asignó el rol '%s' a %s %s",
        current_user.first_name,
        current_user.last_name,
        role_name,
        user.first_name,
        user.last_name,
    )


def block_user(current_user, user):
    """Función para bloquear a un usuario"""
    # Solo alguien con permiso puede bloquear usuarios
    if not can(current_user, "user_update"):
        logging.warning(
            "%s %s intentó bloquear a %s %s sin permiso",
            current_user.first_name,
            current_user.last_name,
            user.first_name,
            user.last_name,
        )
        raise PermissionError("No tiene permisos para bloquear usuarios")
    elif user.is_sysadmin or user.role.name == "admin":
        logging.warning(
            "%s %s intentó bloquear a un admin (%s %s)",
            current_user.first_name,
            current_user.last_name,
            user.first_name,
            user.last_name,
        )
        raise PermissionError("Un admin no puede ser bloqueado")
    else:
        user.is_active = False
        db.session.commit()
        logging.info(
            "El usuario %s %s bloqueó a %s %s",
            current_user.first_name,
            current_user.last_name,
            user.first_name,
            user.last_name,
        )


def unblock_user(user, current_user):
    """Función para desbloquear a un usuario"""
    # Solo alguien con permiso puede desbloquear usuarios
    if not can(current_user, "user_update"):
        logging.warning(
            "%s %s intentó desbloquear a %s %s sin permiso",
            current_user.first_name,
            current_user.last_name,
            user.first_name,
            user.last_name,
        )
        raise PermissionError("No tiene permisos para desbloquear usuarios")

    user.is_active = True
    db.session.commit()
    logging.info(
        "El usuario %s %s desbloqueó a %s %s",
        current_user.first_name,
        current_user.last_name,
        user.first_name,
        user.last_name,
    )


############################-------------------#########################


# Función para listar los usuarios registrados
def user_index(current_user):
    if not can(current_user, "user_index"):
        logging.warning(
            "%s %s intentó listar usuarios sin permiso",
            current_user.first_name,
            current_user.last_name,
        )
        raise PermissionError("No tiene permisos para listar usuarios")

    usuarios = User.query.all()
    logging.info(
        "El usuario %s %s listó todos los usuarios (total: %d)",
        current_user.first_name,
        current_user.last_name,
        len(usuarios),
    )
    return usuarios


# Función para crear usuario //poner current user despues
def create_user(data):
    # if not can(current_user, "user_new"):
    #     logging.warning(
    #         "%s %s intentó crear un usuario pero no tiene permisos",
    #         current_user.first_name,
    #         current_user.last_name,
    #     )
    #     return "No tiene permisos para crear usuarios"

    print(data)
    print(data.get("email"))  # Verificar unicidad del email
    if db.session.query(User).filter_by(email=data["email"]).first():

        return {
            "success": False,
            "message": f"El email '{data.get('email')}' ya está registrado",
        }

    user = User(
        **data
    )  # Desempaqueta un diccionario y lo pasa como argumentos nombrados
    db.session.add(user)
    db.session.commit()
    # logging.info(
    #     "Usuario '%s %s' creado por %s %s",
    #     user.first_name,
    #     user.last_name,
    #     current_user.first_name,
    #     current_user.last_name,
    # )
    return {
        "success": True,
        "message": f"Usuario '{user.first_name} {user.last_name}' creado correctamente",
    }


def update_user(user_id, data):
    """Actualizar un usuario existente"""
    user = get_user_by_id(user_id)
    if not user:
        return {
            "success": False,
            "message": f"Usuario con id {user_id} no encontrado",
        }

    # Verificar unicidad del email solo si cambió
    if data.get("email") != user.email:
        if db.session.query(User).filter_by(email=data["email"]).first():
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
    if data.get("role_id"):
        user.role_id = data["role_id"]
    
    # Actualizar contraseña solo si se proporciona
    if data.get("password"):
        user.password = data["password"]  # El modelo User ya maneja el hash automáticamente
    
    db.session.commit()
    return {
        "success": True,
        "message": f"Usuario '{user.first_name} {user.last_name}' actualizado correctamente",
    }


# Función para eliminar usuario
def delete_user(current_user, user_id):
    if not can(current_user, "user_destroy"):
        logging.warning(
            "%s %s intentó eliminar un usuario sin permisos",
            current_user.first_name,
            current_user.last_name,
        )
        return "No tiene permisos para eliminar usuarios"

    user = User.query.get(user_id)
    # verificamos existencia del usuario
    if not user:
        logging.error(
            "El usuario con id %s no existe (solicitado por %s %s)",
            user_id,
            current_user.first_name,
            current_user.last_name,
        )
        return f"Usuario con id {user_id} no encontrado"
    # evitamos borrar admins
    if user.is_sysadmin:
        logging.warning(
            "%s %s intentó eliminar a un admin (%s %s)",
            current_user.first_name,
            current_user.last_name,
            user.first_name,
            user.last_name,
        )
        return "No se puede eliminar un administrador"

    # Baja lógica - marcar como eliminado
    user.is_deleted = True
    user.is_active = False
    db.session.commit()
    logging.info(
        "Usuario '%s %s' marcado como eliminado por %s %s",
        user.first_name,
        user.last_name,
        current_user.first_name,
        current_user.last_name,
    )
    return f"Usuario '{user.first_name} {user.last_name}' eliminado correctamente"


# Función para mostrar detalle de usuario
def show_user(current_user, user_id):
    if not can(current_user, "user_show"):
        logging.warning(
            "%s %s intentó ver detalles de un usuario sin permisos",
            current_user.first_name,
            current_user.last_name,
        )
        return "No tiene permisos para ver detalle de usuarios"

    user = User.query.get(user_id)
    if not user:
        logging.error(
            "El usuario con id %s no existe (solicitado por %s %s)",
            user_id,
            current_user.first_name,
            current_user.last_name,
        )
        return f"Usuario con id {user_id} no encontrado"

    # Retornamos un diccionario con los datos visibles
    return {
        "id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "is_active": user.is_active,
        "is_sysadmin": user.is_sysadmin,
        "role": user.role.name if user.role else None,
        "created_at": user.created_at,
        "updated_at": user.updated_at,
    }
