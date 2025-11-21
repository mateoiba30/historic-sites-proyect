from flask_smorest import Blueprint
from flask import abort, make_response

from src.api.schemas.reviews_schemas import (
    CreateReviewSchema,
    UpdateReviewSchema,
    ReviewsListResponseSchema,
    ReviewRequestSchema,
    FullReviewSchema,
    UserReviewsListResponseSchema,
)
from src.core.services.reviews_service import (
    get_review_by_id,
    delete_review,
    create_review,
    update_review,
    get_reviews_filtered,
    get_user_review_for_site,
)
from src.core.services.sites.sites_service import get_site_by_id
from src.core.services.auth_service import can
from src.core.services import feature_flags_services
from src.core.utils.logging_config import get_logger
from src.api.decorators.jwt_decorators import jwt_protected
from flask_jwt_extended import current_user
from src.api.schemas.common_schemas import ErrorResponseSchema
from src.core.models.reviews import ReviewStatus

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
@reviews_api_bp.arguments(ReviewRequestSchema, location="query")
@reviews_api_bp.response(400, ErrorResponseSchema)
@reviews_api_bp.response(404, ErrorResponseSchema)
@reviews_api_bp.response(500, ErrorResponseSchema)
@reviews_api_bp.response(200, ReviewsListResponseSchema)
def get_all(args, site_id):
    """
    Obtiene una lista paginada de reseñas aprobadas para un sitio histórico específico.
    """
    # Validar que el sitio exista
    print(site_id)
    site = get_site_by_id(site_id=site_id)
    if not site:
        abort(404, description="Site not found")

    # Obtener reseñas paginadas para el sitio
    pagination = get_reviews_filtered(
        site_id=site_id, **args, status=ReviewStatus.APPROVED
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
@reviews_api_bp.response(403, ErrorResponseSchema)
@reviews_api_bp.arguments(CreateReviewSchema, location="json")
@reviews_api_bp.response(404, ErrorResponseSchema)
@reviews_api_bp.response(500, ErrorResponseSchema)
@reviews_api_bp.response(201, FullReviewSchema)
def create(args, site_id):
    """
    Crear una nueva reseña para un sitio histórico.
    """
    # Validar que las reseñas estén habilitadas
    reviews_enabled_flag = feature_flags_services.get_flag("reviews_enabled")
    if not reviews_enabled_flag or not reviews_enabled_flag.is_active:
        abort(403, description="Las reseñas se encuentran deshabilitadas")

    # Validar que el sitio exista
    site = get_site_by_id(site_id)
    if not site:
        abort(404, description="Site not found")

    # Crear la reseña
    review = create_review(site=site, user=current_user, **args)

    if not review:
        abort(500, description="An unexpected error occurred")

    return review, 201


@reviews_api_bp.put("/<int:site_id>/reviews/<review_id>")
@reviews_api_bp.doc(operationId="updateReview")
@jwt_protected(reviews_api_bp)
@reviews_api_bp.arguments(UpdateReviewSchema, location="json")
@reviews_api_bp.response(400, ErrorResponseSchema)
@reviews_api_bp.response(403, ErrorResponseSchema)
@reviews_api_bp.response(404, ErrorResponseSchema)
@reviews_api_bp.response(500, ErrorResponseSchema)
@reviews_api_bp.response(200, FullReviewSchema)
def update_review_with_id(args, site_id, review_id):
    """
    Actualizar una reseña por su ID y el ID del sitio.
    Permite actualizar el comentario (content) y las estrellas (rating).
    """
    # Verificar que la reseña exista y pertenezca al sitio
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

    if review.site_id != site_id:
        abort(404, description="Site not found")

    # Obtener usuario actual y validar permisos
    user = current_user
    logger.debug(
        f"Usuario intentando actualizar review: {user.email}, is_sysadmin: {user.is_sysadmin}, is_active: {user.is_active}"
    )

    # Rechazar si no es el dueño O si no tiene el permiso
    # Pero permitir si es el dueño (aunque no tenga permiso)
    if not (review.user_id == user.id or can(user, "reviews_destroy")):
        logger.warning(
            f"Permiso denegado para usuario {user.email} (is_sysadmin={user.is_sysadmin}, is_active={user.is_active})"
        )
        abort(403, description="You do not have permission to perform this action")

    # Actualizar la reseña
    updated_review = update_review(
        review_id=review_id_int,
        rating=args["rating"],
        content=args["content"],
    )

    if not updated_review:
        abort(500, description="An unexpected error occurred")

    return updated_review, 200


@reviews_api_bp.delete("/<int:site_id>/reviews/<review_id>")
@reviews_api_bp.doc(operationId="deleteReview")
@jwt_protected(reviews_api_bp)
@reviews_api_bp.response(204)
def delete_review_with_id(site_id, review_id):
    """
    Eliminar una reseña por su ID y el ID del sitio.
    """

    # Verificar que la reseña exista y pertenezca al sitio
    review = get_review_by_id(review_id)
    if not review:
        abort(404, description="Review not found")

    # Obtener usuario actual y validar permisos
    user = current_user
    logger.debug(
        f"Usuario intentando eliminar review: {user.email}, is_sysadmin: {user.is_sysadmin}, is_active: {user.is_active}"
    )

    # Rechazar si no es el dueño O si no tiene el permiso
    # Pero permitir si es el dueño (aunque no tenga permiso)
    if not (review.user_id == user.id or can(user, "reviews_destroy")):
        logger.warning(
            f"Permiso denegado para usuario {user.email} (is_sysadmin={user.is_sysadmin}, is_active={user.is_active})"
        )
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
@reviews_api_bp.response(200, UserReviewsListResponseSchema)
def get_my_reviews(args):
    """
    Obtiene una lista de reseñas creadas por el usuario autenticado.
    """

    # Obtener reseñas del usuario autenticado
    reviews = get_reviews_filtered(**args, user_email=current_user.email)

    # Formatear respuesta
    return {
        "data": reviews.items,
        "meta": {
            "page": reviews.page,
            "per_page": reviews.per_page,
            "total": reviews.total,
        },
    }, 200


@reviews_api_bp.get("/<int:site_id>/reviews/me")
@reviews_api_bp.doc(operationId="getCurrentUserReviewForSite")
@jwt_protected(reviews_api_bp)
@reviews_api_bp.response(404, ErrorResponseSchema)
@reviews_api_bp.response(200, FullReviewSchema)
def get_user_review(site_id):
    """
    Devuelve la reseña del usuario para el sitio.
    """

    review = get_user_review_for_site(site_id, current_user)

    if not review:
        abort(404, description="No tienes una reseña creada para este sitio.")

    return review
