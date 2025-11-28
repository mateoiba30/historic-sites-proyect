from flask import request
from flask_wtf.csrf import CSRFProtect

csrf = CSRFProtect()


def is_api_request():
    """Verifica si la solicitud es para la API."""
    return request.path.startswith("/api")


def csrf_init(app):
    csrf.init_app(app)

    # Excluir rutas de API de la verificación CSRF
    # Flask-WTF verifica CSRF automáticamente usando un hook before_request
    # Usamos un hook before_request que verifica si es una ruta de API
    # y en ese caso marca la vista como exenta dinámicamente
    @app.before_request
    def exempt_api_from_csrf():
        if is_api_request():
            # Marcar la vista actual como exenta de CSRF
            # Flask-WTF verifica si una vista tiene el atributo csrf_exempt
            from flask import current_app

            if request.endpoint:
                view_func = current_app.view_functions.get(request.endpoint)
                if view_func and not hasattr(view_func, "csrf_exempt"):
                    # Marcar la función como exenta usando el decorador
                    csrf.exempt(view_func)
