from flask.views import MethodView
from flask_smorest import Blueprint

from flask import abort, make_response, request

from src.api.schemas.reviews_schemas import (
    ReviewSchema,
    ReviewCreateSchema,
    ReviewsListResponseSchema,
)
from src.core.services.reviews_service import (
    get_review_by_id,
    delete_review,
    create_review,
    get_reviews_filtered,
)
from src.core.services.sites.sites_service import get_site_by_id
from src.core.services.auth_service import can
from src.core.utils.logging_config import get_logger
from src.api.decorators.jwt_decorators import jwt_protected
from flask_jwt_extended import current_user

logger = get_logger(__name__)

reviews_api_bp = Blueprint(
    "api-reviews",
    __name__,
    url_prefix="/sites",
    description="Operaciones para reseñas",
)


@reviews_api_bp.errorhandler(422)
def handle_validation_error(error):
    """Maneja errores de validación de Marshmallow (422) y los convierte a 400"""
    # Extraer los mensajes, eliminando el nivel "json" si existe
    messages = error.data.get("messages", {})
    if "json" in messages:
        # Si hay un nivel "json", usar su contenido directamente
        details = messages["json"]
    else:
        # Si no hay nivel "json", usar los mensajes directamente
        details = messages

    # Si hay error de rating (no es 1, 2, 3, 4 o 5), formatear el error específicamente
    if "rating" in details:
        rating_errors = details["rating"]
        # Normalizar el mensaje de error del rating
        if isinstance(rating_errors, list):
            details["rating"] = ["Must be between 1 and 5"]
        else:
            details["rating"] = ["Must be between 1 and 5"]

    return {
        "error": {
            "code": "invalid_data",
            "message": "Invalid input data",
            "details": details,
        }
    }, 400


@reviews_api_bp.errorhandler(400)
def handle_bad_request(error):
    """Maneja errores 400 y devuelve formato JSON"""
    # Si error.description es un diccionario con details, usarlo
    if isinstance(error.description, dict) and "details" in error.description:
        return {
            "error": {
                "code": "invalid_data",
                "message": "Invalid input data",
                "details": error.description["details"],
            }
        }, 400

    # Caso por defecto
    return {"error": {"code": "invalid_data", "message": "Invalid input data"}}, 400


@reviews_api_bp.route("/<int:site_id>/reviews")
class Reviews(MethodView):
    @jwt_protected(reviews_api_bp)
    @reviews_api_bp.response(200, ReviewsListResponseSchema)
    def get(self, site_id):
        """
        Obtiene una lista paginada de reseñas para un sitio histórico específico.
        """
        # Validar que el sitio exista
        site = get_site_by_id(site_id)
        if not site:
            abort(404, description="Site not found")

        # Obtener parámetros de paginación de la query string
        page = request.args.get("page", 1, type=int)

        # Validar que page sea positivo
        if page < 1:
            page = 1

        # Obtener y validar per_page
        per_page_str = request.args.get("per_page")
        if per_page_str is None:
            # Si no se proporciona, usar valor por defecto
            per_page = 10
        else:
            # Intentar convertir a integer
            try:
                per_page = int(per_page_str)
            except (ValueError, TypeError):
                # Si no es un integer válido, devolver error
                abort(
                    400,
                    description={
                        "details": {"per_page": ["Must be between 1 and 100"]}
                    },
                )

            # Validar que per_page esté entre 1 y 100
            if per_page < 1 or per_page > 100:
                abort(
                    400,
                    description={
                        "details": {"per_page": ["Must be between 1 and 100"]}
                    },
                )

        # Obtener reseñas paginadas para el sitio
        pagination = get_reviews_filtered(
            site_id=site_id,
            page=page,
            per_page=per_page,
        )

        # Formatear respuesta
        return {
            "data": pagination.items if pagination else [],
            "meta": {
                "page": pagination.page if pagination else page,
                "per_page": pagination.per_page if pagination else per_page,
                "total": pagination.total if pagination else 0,
            },
        }, 200

    @jwt_protected(reviews_api_bp)
    @reviews_api_bp.arguments(ReviewCreateSchema, location="json")
    @reviews_api_bp.response(201, ReviewSchema)
    def post(self, data, site_id):
        """
        Crear una nueva reseña para un sitio histórico.
        """
        # Validar que el site_id del path coincida con el del body
        if data.get("site_id") != site_id:
            abort(
                400,
                description={
                    "details": {
                        "site_id": [
                            "Site ID in path must match site_id in request body"
                        ]
                    }
                },
            )

        # Validar que el sitio exista
        site = get_site_by_id(site_id)
        if not site:
            abort(404, description="Site not found")

        # Crear la reseña
        review = create_review(
            site_id=site_id,
            user_email=current_user.email,
            rating=data["rating"],
            content=data.get("comment", ""),
        )

        if not review:
            abort(500, description="An unexpected error occurred")

        return review, 201


@reviews_api_bp.route("/<int:site_id>/reviews/<review_id>")
class Review(MethodView):
    @jwt_protected(reviews_api_bp)
    @reviews_api_bp.response(200, ReviewSchema)
    def get(self, site_id, review_id):
        """
        Obtener una reseña por su ID y el ID del sitio.
        """
        # Obtener usuario actual y validar permisos
        user = current_user
        if not can(user, "reviews_show"):
            abort(403, description="You do not have permission to access this review")

        # Validar que review_id sea un entero positivo
        try:
            review_id_int = int(review_id)
            if review_id_int <= 0:
                raise ValueError("Must be a positive integer")
        except (ValueError, TypeError):
            abort(
                400,
                description={"details": {"review_id": ["Must be a positive integer"]}},
            )

        review = get_review_by_id(review_id_int)
        if not review:
            abort(404, description="Review not found")

        # Verificar que la reseña pertenezca al sitio especificado
        if review.site_id != site_id:
            abort(404, description="Site not found")

        return review

    @jwt_protected(reviews_api_bp)
    @reviews_api_bp.response(204)
    def delete(self, site_id, review_id):
        """
        Eliminar una reseña por su ID y el ID del sitio.
        """
        # Obtener usuario actual y validar permisos
        user = current_user
        if not can(user, "reviews_destroy"):
            abort(403, description="You do not have permission to access this review")

        # Validar que review_id sea un entero positivo
        try:
            review_id_int = int(review_id)
            if review_id_int <= 0:
                raise ValueError("Must be a positive integer")
        except (ValueError, TypeError):
            abort(
                400,
                description={"details": {"review_id": ["Must be a positive integer"]}},
            )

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
