from src.api.controllers.auth_api_controller import auth_api_bp
from src.api.controllers.sites_api_controller import sites_api_bp
from src.api.controllers.reviews_api_controller import reviews_api_bp
from src.api.controllers.provinces_api_controller import provinces_api_bp
from src.api.controllers.tags_api_controller import tags_api_bp
from src.api.controllers.feature_flags_api_controller import feature_flags_api_bp


def register_api_blueprints(api):

    api_blueprints = [
        auth_api_bp,
        sites_api_bp,
        reviews_api_bp,
        provinces_api_bp,
        tags_api_bp,
        feature_flags_api_bp,
    ]

    for bp in api_blueprints:
        # Todos los blueprints se registran con el prefijo "/api" para evitar conflictos
        # con las rutas del portal de administración:
        api.register_blueprint(bp, url_prefix=f"/api{bp.url_prefix}")
