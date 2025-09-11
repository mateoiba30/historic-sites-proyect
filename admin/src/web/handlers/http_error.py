from dataclasses import dataclass
from flask import render_template


@dataclass
class HttpError:
    code: int
    message: str
    description: str


def not_found(error):
    """Manejador para el error HTTP 404 (Not Found)"""

    return render_template('http_error.html', error=HttpError(
        code=404,
        message='Página no encontrada',
        description='Lo sentimos, la página que estás buscando no existe.',
    )), 404


def unauthorized(error):
    """Manejador para el error HTTP 401 (Unauthorized)"""

    return render_template('http_error.html', error=HttpError(
        code=401,
        message='No autorizado',
        description='Necesitas iniciar sesión o no tienes permisos para acceder a este recurso.',
    )), 401


def internal_server_error(error):
    """Manejador para el error HTTP 500 (Internal Server Error)"""

    return render_template('http_error.html', error=HttpError(
        code=500,
        message='Error interno del servidor',
        description='Ha ocurrido un error inesperado. Intentalo de nuevo más tarde.',
    )), 500
