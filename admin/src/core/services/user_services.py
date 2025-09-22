import logging
from core.utils.db import db
from core.models import User, Role, Permission

# Configurar logging 
logging.basicConfig(filename="app.log", level=logging.INFO)

# Función verificar si un usuario posee cierto permiso
def user_has_permission(user, permission):
    if not user.role:
        return False
    return any(p.name == permission for p in user.role.permissions)
    
# Función para asignar o modificar el rol de un usuario    
def assign_role(user, role_name, current_user):
    # Solo alguien con permiso específico puede asignar roles
    if not user_has_permission(current_user, "user_update"):
        logging.warning("%s intentó asignar rol '%s' a %s sin permiso",
                        current_user.username, role_name, user.username)
        raise PermissionError("No tiene permisos para asignar roles")
    role = Role.query.filter_by(name=role_name).first()
    if not role:
        logging.error("El rol '%s' no existe (solicitado por %s)",
                      role_name, current_user.username)
        raise ValueError(f"El rol '{role_name}' no existe")
    user.role = role
    db.session.commit()
    logging.info("El usuario %s asignó el rol '%s' a %s",
                 current_user.username, role_name, user.username)
    
# Función para el desbloqueo del usuario especificado      
def block_user(current_user, user):
    # Solo alguien con permiso puede bloquear usuarios
    if not user_has_permission(current_user, "user_update"):
        logging.warning("%s intentó bloquear a %s sin permiso",
                        current_user.username, user.username)
        raise PermissionError("No tiene permisos para bloquear usuarios")
    elif user.is_admin:
        logging.warning("%s intentó bloquear a un admin (%s)",
                        current_user.username, user.username)
        raise PermissionError("Un admin no puede ser bloqueado")
    else:
        user.enabled= False
        db.session.commit()
        logging.info("El usuario %s bloqueó a %s",
                 current_user.username, user.username)
        
# Función para el desbloqueo del usuario especificado 
def unblock_user(user, current_user):
    # Solo alguien con permiso puede desbloquear usuarios
    if not user_has_permission(current_user, "user_update"):
        logging.warning("%s intentó desbloquear a %s sin permiso",
                        current_user.username, user.username)
        raise PermissionError("No tiene permisos para bloquear usuarios")
    user.enabled = True
    db.session.commit()
    logging.info("El usuario %s desbloqueó a %s",
                 current_user.username, user.username)
    
    
# Función para listar los usuarios registrados
def user_index(current_user):
    if not user_has_permission(current_user, "user_index"):
        logging.warning("%s intentó listar usuarios sin permiso",
                        current_user.username)
        raise PermissionError("No tiene permisos para listar usuarios")

    usuarios = User.query.all()
    logging.info("El usuario %s listó todos los usuarios (total: %d)",
                 current_user.username, len(usuarios))
    return usuarios

# Función para crear usuario
def create_user(current_user, data):
    if not user_has_permission(current_user, "user_new"):
        logging.warning("%s intentó crear un usuario pero no tiene permisos", current_user.username)
        return "No tiene permisos para crear usuarios"

    # Verificar unicidad
    if User.query.filter_by(username=data.get("username")).first():
        logging.error("Intento de crear usuario fallido: el username '%s' ya existe (solicitado por %s)",
                  data.get("username"), current_user.username)
        return f"El nombre de usuario '{data.get('username')}' ya existe"

    if User.query.filter_by(email=data.get("email")).first():
        logging.error("Intento de crear usuario fallido: el email '%s' ya está registrado (solicitado por %s)",
                  data.get("email"), current_user.username)
        return f"El email '{data.get('email')}' ya está registrado"

    if User.query.filter_by(password=data.get("password")).first():
        logging.error("Intento de crear usuario fallido: la contraseña ya está en uso (solicitado por %s)",
                  current_user.username)
        return "La contraseña ya se encuentra en uso"

    user = User(**data)  # Desempaqueta un diccionario y lo pasa como argumentos nombrados
    db.session.add(user)
    db.session.commit()
    logging.info("Usuario '%s' creado por %s", user.username, current_user.username)
    return f"Usuario '{user.username}' creado correctamente"


# Función para eliminar usuario
def delete_user(current_user, user_id):
    if not user_has_permission(current_user, "user_destroy"):
        logging.warning("%s intentó eliminar un usuario sin permisos", current_user.username)
        return "No tiene permisos para eliminar usuarios"

    user = User.query.get(user_id)
    # verificamos existencia del usuario
    if not user:
        logging.error("El usuario '%s' no existe (solicitado por %s)",
                      user.name, current_user.username)
        return f"Usuario con id {user_id} no encontrado"
    # evitamos borrar admins
    if user.is_admin:  
        logging.warning("%s intentó eliminar a un admin (%s)",
                        current_user.username, user.username)
        return "No se puede eliminar un administrador"

    db.session.delete(user)
    db.session.commit()
    logging.info("Usuario '%s' eliminado por %s", user.username, current_user.username)
    return f"Usuario '{user.username}' eliminado correctamente"


# Función para mostrar detalle de usuario
def show_user(current_user, user_id):
    if not user_has_permission(current_user, "user_show"):
        logging.warning("%s intentó ver detalles de un usuario sin permisos", current_user.username)
        return "No tiene permisos para ver detalle de usuarios"

    user = User.query.get(user_id)
    if not user:
        logging.error("El usuario '%s' no existe (solicitado por %s)",
                      user.name, current_user.username)
        return f"Usuario con id {user_id} no encontrado"

    # Retornamos un diccionario con los datos visibles
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "enabled": user.enabled,
        "role": user.role.name if user.role else None,
        "created_at": user.created_at,
        "updated_at": user.updated_at,
    }
