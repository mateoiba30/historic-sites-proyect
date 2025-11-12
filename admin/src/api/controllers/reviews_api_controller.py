from flask.views import MethodView
from flask_smorest import Blueprint

from flask import abort, make_response

from src.api.schemas.reviews_schemas import ReviewSchema
from src.core.services.reviews_service import get_review_by_id, delete_review
from src.core.services.auth_service import is_authenticated, current_user, can
from src.core.utils.logging_config import get_logger

logger = get_logger(__name__)

reviews_api_bp = Blueprint(
    "api_reviews",
    __name__,
    url_prefix="/sites",
    description="Operaciones para reseñas",
)


@reviews_api_bp.errorhandler(400)
def handle_bad_request(error):
    """Maneja errores 400 y devuelve formato JSON"""
    # Si error.description es un diccionario con details, usarlo
    if isinstance(error.description, dict) and "details" in error.description:
        return {
            "error": {
                "code": "invalid_data",
                "message": "Invalid input data",
                "details": error.description["details"]
            }
        }, 400
    
    # Caso por defecto
    return {
        "error": {
            "code": "invalid_data",
            "message": "Invalid input data"
        }
    }, 400


@reviews_api_bp.errorhandler(401)
def handle_unauthorized(error):
    """Maneja errores 401 y devuelve formato JSON"""
    return {
        "error": {
            "code": "unauthorized",
            "message": "Authentication required"
        }
    }, 401


@reviews_api_bp.errorhandler(403)
def handle_forbidden(error):
    """Maneja errores 403 y devuelve formato JSON"""
    return {
        "error": {
            "code": "forbidden",
            "message": "You do not have permission to access this review"
        }
    }, 403


@reviews_api_bp.errorhandler(404)
def handle_not_found(error):
    """Maneja errores 404 y devuelve formato JSON"""
    # Usar el mensaje de error.description si está disponible, sino usar el por defecto
    message = error.description if error.description else "Site not found"
    return {
        "error": {
            "code": "not_found",
            "message": message
        }
    }, 404


@reviews_api_bp.errorhandler(500)
def handle_server_error(error):
    """Maneja errores 500 y devuelve formato JSON"""
    return {
        "error": {
            "code": "server_error",
            "message": "An unexpected error occurred"
        }
    }, 500


@reviews_api_bp.route("/<int:site_id>/reviews/<review_id>")
class Review(MethodView):
    @reviews_api_bp.response(200, ReviewSchema)
    def get(self, site_id, review_id):
        """
        Obtener una reseña por su ID y el ID del sitio.
        """
        # Validar autenticación
        # if not is_authenticated():
        #     abort(401, description="Authentication required")
        
        # Obtener usuario actual y validar permisos
        # user = current_user()
        # if not user or not can(user, "reviews_show"):
        #     abort(403, description="You do not have permission to access this review")
        
        # Validar que review_id sea un entero positivo
        try:
            review_id_int = int(review_id)
            if review_id_int <= 0:
                raise ValueError("Must be a positive integer")
        except (ValueError, TypeError):
            abort(400, description={
                "details": {
                    "review_id": [
                        "Must be a positive integer"
                    ]
                }
            })
        
        review = get_review_by_id(review_id_int)
        if not review:
            abort(404, description="Review not found")
        
        # Verificar que la reseña pertenezca al sitio especificado
        if review.site_id != site_id:
            abort(404, description="Site not found")
        
        return review

    @reviews_api_bp.response(204)
    def delete(self, site_id, review_id):
        """
        Eliminar una reseña por su ID y el ID del sitio.
        """
        # Validar autenticación
        # if not is_authenticated():
        #     abort(401, description="Authentication required")
        
        # Obtener usuario actual y validar permisos
        user = current_user()
        # if not user or not can(user, "reviews_destroy"):
        #     abort(403, description="You do not have permission to access this review")
        
        # Validar que review_id sea un entero positivo
        try:
            review_id_int = int(review_id)
            if review_id_int <= 0:
                raise ValueError("Must be a positive integer")
        except (ValueError, TypeError):
            abort(400, description={
                "details": {
                    "review_id": [
                        "Must be a positive integer"
                    ]
                }
            })
        
        # Verificar que la reseña exista y pertenezca al sitio
        review = get_review_by_id(review_id_int)
        if not review:
            abort(404, description="Review not found")
        
        if review.site_id != site_id:
            abort(404, description="Site not found")
        
        # Eliminar la reseña
        if not delete_review(review_id_int):
            abort(500, description="An unexpected error occurred")
        
        response = make_response("", 204)
        response.headers["Content-Type"] = "no content"
        return response