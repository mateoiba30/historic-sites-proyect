from flask import g
from src.core.services import auth_service

def register_custom_jinja_functions(app):
    def can(permission: str):
        """Devuelve True/False si el usuario actual tiene un permiso."""
        user = getattr(g, "user", None)
        if not user:
            return False
        return auth_service.can(user, permission)
    app.add_template_global(can, name="can")
