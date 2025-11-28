from functools import wraps

from flask_jwt_extended import jwt_required


def jwt_protected(bp):
    """
    Marca una ruta como protegida.

    Aplica el decorador jwt_required y otros de documentación
    """

    def decorator(fn):
        # Encapsula los decoradores de Flask-Smorest y JWT
        @bp.doc(security=[{"cookieAuth": []}])
        @bp.response(
            401, description="No autorizado. Token JWT ausente, inválido o expirado."
        )
        @bp.response(422, description="Token JWT malformado o inválido.")
        @bp.response(
            403, description="Prohibido. El usuario no tiene permisos suficientes."
        )
        @wraps(fn)
        @jwt_required()
        def wrapper(*args, **kwargs):
            return fn(*args, **kwargs)

        return wrapper

    return decorator
