from flask import g, request

from src.core.services.auth_service import load_session_user
from src.core.utils.logging_config import get_logger

logger = get_logger(__name__)


def auth_middlewares(app):
    @app.before_request
    def load_user():
        load_session_user()

        # Log de requests importantes (no estáticos)
        if not request.endpoint or not request.endpoint.startswith("static"):
            user_info = (
                f" - Usuario: {g.user.email}"
                if hasattr(g, "user") and g.user
                else " - No autenticado"
            )
            logger.info(f"{request.method} {request.path}{user_info}")
