from flask import current_app, g
from src.core.services import auth_service


def register_custom_jinja_functions(app):
    def can(permission: str):
        """Devuelve True/False si el usuario actual tiene un permiso."""
        user = getattr(g, "user", None)
        if not user:
            return False
        return auth_service.can(user, permission)

    def image_url(url):
        if url is None:
            return None
        client = current_app.storage
        return client.presigned_get_object(
            bucket_name=current_app.config["MINIO_BUCKET"],
            object_name=url,
        )

    app.add_template_global(can, name="can")
    app.add_template_global(image_url, name="image_url")
