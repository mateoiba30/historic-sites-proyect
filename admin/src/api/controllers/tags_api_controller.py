from flask_smorest import Blueprint
from http import HTTPStatus

from src.api.schemas.common_schemas import PaginationRequestSchema, ErrorResponseSchema
from src.api.schemas.tags_schemas import (
    TagsListResponseSchema,
)
from src.core.services.tags_service import get_active_tags_name_asc_paginated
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
@tags_api_bp.arguments(PaginationRequestSchema, location="query")
@tags_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
@tags_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
@tags_api_bp.response(HTTPStatus.OK, TagsListResponseSchema)
def get_all_tags(args):
    """
    Obtener todos los tags activos disponibles con paginación.
    """

    tags = get_active_tags_name_asc_paginated(**args)
    return {
        "data": tags.items,
        "meta": {
            "page": tags.page,
            "per_page": tags.per_page,
            "total": tags.total,
        },
    }
