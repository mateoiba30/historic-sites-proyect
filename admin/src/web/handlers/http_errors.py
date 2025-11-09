from flask import render_template, g, request, jsonify
from src.core.services.auth_service import is_authenticated, load_session_user
from src.core.utils.logging_config import get_logger

logger = get_logger(__name__)


def is_api_request():
    """Verifica si la solicitud es para la API."""
    return request.path.startswith("/api")


def get_error_code_for_api(code: int, message: str):
    """Obtiene un código de error apropiado para respuestas JSON de la API."""
    error_codes = {
        400: "invalid_query",
        401: "unauthorized",
        403: "forbidden",
        404: "not_found",
        405: "method_not_allowed",
        408: "request_timeout",
        429: "too_many_requests",
        500: "internal_server_error",
        502: "bad_gateway",
        503: "service_unavailable",
        504: "gateway_timeout",
    }
    return error_codes.get(code, message.lower().replace(" ", "_"))


def render_error(code: int, message: str, description: str, error: str):
    """Renderiza un template de error con layout dinámico según autenticación.

    Si la solicitud es para la API, devuelve JSON en lugar de HTML.
    """

    # Si es una solicitud de API, devolver JSON
    if is_api_request():
        return (
            jsonify(
                {
                    "error": {
                        "code": get_error_code_for_api(code, message),
                        "message": description,
                        "details": error.description,
                    }
                }
            ),
            code,
        )

    # Para solicitudes web, renderizar HTML
    load_session_user()

    return (
        render_template(
            "http_error.html.jinja",
            layout=(
                "layouts/app.html.jinja"
                if is_authenticated()
                else "layouts/__base.html.jinja"
            ),
            code=code,
            message=message,
            description=description,
            error=error,
        ),
        code,
    )


def register_error_handlers(app):
    """Registra los controladores personalizados de errores HTTP."""

    @app.errorhandler(400)
    def bad_request(error):
        """Controlador para el código de error HTTP 400 (Bad Request)"""
        user_info = (
            f" - Usuario: {g.user.email}" if hasattr(g, "user") and g.user else ""
        )
        logger.warning(f"Error 400 en {request.url}{user_info} - {str(error)}")
        return render_error(
            code=400,
            message="Petición incorrecta",
            description="El servidor no pudo entender tu solicitud. Verifica los datos e inténtalo nuevamente.",
            error=error,
        )

    @app.errorhandler(401)
    def unauthorized(error):
        """Controlador para el código de error HTTP 401 (Unauthorized)"""
        logger.warning(f"Error 401 - Acceso no autorizado a {request.url}")
        return render_error(
            code=401,
            message="No autorizado",
            description="Necesitas iniciar sesión para acceder a esta página.",
            error=error,
        )

    @app.errorhandler(403)
    def forbidden(error):
        """Controlador para el código de error HTTP 403 (Forbidden)"""
        user_info = (
            f" - Usuario: {g.user.email}" if hasattr(g, "user") and g.user else ""
        )
        logger.warning(f"Error 403 - Acceso denegado a {request.url}{user_info}")
        return render_error(
            code=403,
            message="Acceso denegado",
            description="No tienes permiso para acceder a este recurso.",
            error=error,
        )

    @app.errorhandler(404)
    def not_found(error):
        """Controlador para el código de error HTTP 404 (Not Found)"""
        logger.info(f"Error 404 - Página no encontrada: {request.url}")
        return render_error(
            code=404,
            message="Página no encontrada",
            description=error.description
            or "La página que buscas no existe o ha sido movida.",
            error=error,
        )

    @app.errorhandler(405)
    def method_not_allowed(error):
        """Controlador para el código de error HTTP 405 (Method Not Allowed)"""
        return render_error(
            code=405,
            message="Método no permitido",
            description="El método de la solicitud no está permitido para este recurso.",
            error=error,
        )

    @app.errorhandler(408)
    def request_timeout(error):
        """Controlador para el código de error HTTP 408 (Request Timeout)"""
        return render_error(
            code=408,
            message="Tiempo de espera agotado",
            description="El servidor tardó demasiado en responder. Intenta de nuevo más tarde.",
            error=error,
        )

    @app.errorhandler(429)
    def too_many_requests(error):
        """Controlador para el código de error HTTP 429 (Too Many Requests)"""
        return render_error(
            code=429,
            message="Demasiadas solicitudes",
            description="Has hecho demasiadas solicitudes en poco tiempo. Espera un momento e inténtalo otra vez.",
            error=error,
        )

    @app.errorhandler(500)
    def internal_server_error(error):
        """Controlador para el código de error HTTP 500 (Internal Server Error)"""
        user_info = (
            f" - Usuario: {g.user.email}" if hasattr(g, "user") and g.user else ""
        )
        logger.error(
            f"Error 500 - Error interno del servidor en {request.url}{user_info} - {str(error)}"
        )
        return render_error(
            code=500,
            message="Error interno del servidor",
            description="Ocurrió un error inesperado. Nuestro equipo ya está trabajando para solucionarlo.",
            error=error,
        )

    @app.errorhandler(502)
    def bad_gateway(error):
        """Controlador para el código de error HTTP 502 (Bad Gateway)"""
        return render_error(
            code=502,
            message="Error de conexión",
            description="El servidor tuvo un problema al comunicarse con otro servicio.",
            error=error,
        )

    @app.errorhandler(503)
    def service_unavailable(error):
        """Controlador para el código de error HTTP 503 (Service Unavailable)"""
        return render_error(
            code=503,
            message="Servicio no disponible",
            description="Estamos realizando mantenimiento o el servicio está temporalmente fuera de línea.",
            error=error,
        )

    @app.errorhandler(504)
    def gateway_timeout(error):
        """Controlador para el código de error HTTP 504 (Gateway Timeout)"""
        return render_error(
            code=504,
            message="Tiempo de espera del servidor agotado",
            description="Uno de los servicios tardó demasiado en responder. Intenta nuevamente más tarde.",
            error=error,
        )
