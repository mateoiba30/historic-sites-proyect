from flask_smorest import Blueprint
from flask import abort, make_response

from src.api.schemas.reviews_schemas import (
    ReviewSchema,
    ReviewCreateSchema,
    ReviewsListResponseSchema,
    ReviewRequestSchema,
)
from src.core.services.reviews_service import (
    get_review_by_id,
    delete_review,
    create_review,
    get_reviews_filtered,
    is_review_from_user,
)
from src.core.services.sites.sites_service import get_site_by_id
from src.core.services.auth_service import can
from src.core.utils.logging_config import get_logger
from src.api.decorators.jwt_decorators import jwt_protected
from flask_jwt_extended import current_user
from src.api.schemas.sites_schemas import ErrorResponseSchema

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


@reviews_api_bp.get("/<int:site_id>/reviews")
@reviews_api_bp.doc(operationId="getAllReviews")
@jwt_protected(reviews_api_bp)
@reviews_api_bp.arguments(ReviewRequestSchema, location="query")
@reviews_api_bp.response(400, ErrorResponseSchema)
@reviews_api_bp.response(404, ErrorResponseSchema)
@reviews_api_bp.response(500, ErrorResponseSchema)
@reviews_api_bp.response(200, ReviewsListResponseSchema)
def get_all(args, site_id):
    """
    Obtiene una lista paginada de reseñas para un sitio histórico específico.
    """
    # Validar que el sitio exista
    print(site_id)
    site = get_site_by_id(site_id=site_id)
    if not site:
        abort(404, description="Site not found")

    # Obtener reseñas paginadas para el sitio
    pagination = get_reviews_filtered(
        site_id=site_id,
        **args,
    )

    # Formatear respuesta
    return {
        "data": pagination.items,
        "meta": {
            "page": pagination.page,
            "per_page": pagination.per_page,
            "total": pagination.total,
        },
    }, 200


@reviews_api_bp.post("/<int:site_id>/reviews")
@reviews_api_bp.doc(operationId="createReview")
@jwt_protected(reviews_api_bp)
@reviews_api_bp.arguments(ReviewCreateSchema, location="json")
@reviews_api_bp.response(404, ErrorResponseSchema)
@reviews_api_bp.response(500, ErrorResponseSchema)
@reviews_api_bp.response(201, ReviewSchema)
def create(args, site_id):
    """
    Crear una nueva reseña para un sitio histórico.
    """
    # Validar que el sitio exista
    site = get_site_by_id(site_id)
    if not site:
        abort(404, description="Site not found")

    # Crear la reseña
    review = create_review(site_id=site_id, user_email=current_user.email, **args)

    if not review:
        abort(500, description="An unexpected error occurred")

    return review, 201


@reviews_api_bp.get("/<int:site_id>/reviews/<review_id>")
@reviews_api_bp.doc(operationId="getReviewById")
@jwt_protected(reviews_api_bp)
@reviews_api_bp.response(404, ErrorResponseSchema)
@reviews_api_bp.response(403, ErrorResponseSchema)
@reviews_api_bp.response(500, ErrorResponseSchema)
@reviews_api_bp.response(200, ReviewSchema)
def get_by_id(site_id, review_id):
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


@reviews_api_bp.delete("/<int:site_id>/reviews/<review_id>")
@reviews_api_bp.doc(operationId="deleteReview")
@jwt_protected(reviews_api_bp)
@reviews_api_bp.response(204)
def delete_review_with_id(site_id, review_id):
    """
    Eliminar una reseña por su ID y el ID del sitio.
    """
    # Obtener usuario actual y validar permisos
    user = current_user
    if not can(user, "reviews_destroy"):
        abort(403, description="You do not have permission to perform this action")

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


@reviews_api_bp.get("/me/reviews")
@reviews_api_bp.doc(operationId="getMyReviews")
@jwt_protected(reviews_api_bp)
@reviews_api_bp.arguments(ReviewRequestSchema, location="query")
@reviews_api_bp.response(500, ErrorResponseSchema)
@reviews_api_bp.response(200, ReviewsListResponseSchema)
def get_my_reviews(args):
    """
    Obtiene una lista de reseñas creadas por el usuario autenticado.
    """
    user_email = current_user.email

    # Obtener reseñas del usuario autenticado
    reviews = get_reviews_filtered(user_email=user_email, **args)

    # Formatear respuesta
    return {
        "data": reviews.items,
        "meta": {
            "page": reviews.page,
            "per_page": reviews.per_page,
            "total": reviews.total,
        },
    }, 200


@reviews_api_bp.get("/<int:site_id>/reviews/<int:review_id>/me")
@reviews_api_bp.doc(operationId="checkIfReviewIsFromUser")
@jwt_protected(reviews_api_bp)
@reviews_api_bp.response(404, ErrorResponseSchema)
@reviews_api_bp.response(200)
def check_if_review_is_mine(site_id, review_id):
    """
    Verificar si una reseña pertenece al usuario autenticado.
    """
    # Verificar que la reseña exista
    review = get_review_by_id(review_id)
    if not review:
        abort(404, description="Review not found")

    # Verificar que la reseña pertenezca al sitio especificado
    if review.site_id != site_id:
        abort(404, description="Site not found or does not match review site-id")

    # Verificar si la reseña es del usuario actual
    is_mine = is_review_from_user(review_id, current_user.email)
    if is_mine is None:
        abort(500, description="An unexpected error occurred")

    return {"status": is_mine}, 200
