from flask_smorest import Blueprint
from http import HTTPStatus
from flask import abort
from src.api.schemas.tags_schemas import TagsListResponseSchema, ErrorResponseSchema
from src.core.services.tags_service import get_active_tags_name_asc
from src.core.utils.logging_config import get_logger

logger = get_logger(__name__)

tags_api_bp = Blueprint(
    "api-tags",
    __name__,
    url_prefix="/tags",
    description="Operaciones para tags",
)


@tags_api_bp.get("/")
@tags_api_bp.doc(operationId="getAllTags")
@tags_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
@tags_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
@tags_api_bp.response(HTTPStatus.OK, TagsListResponseSchema)
def get_all_tags():
    """
    Obtener todos los tags disponibles.
    """

    tags = get_active_tags_name_asc()
    if not tags:
        abort(HTTPStatus.INTERNAL_SERVER_ERROR, description="No tags found")
    return {"data": tags}
