from flask_smorest import Blueprint
from http import HTTPStatus
from src.api.schemas.provinces_schemas import (
    ProvincesListResponseSchema,
)
from src.api.schemas.common_schemas import PaginationRequestSchema, ErrorResponseSchema
from src.core.utils.logging_config import get_logger
from src.core.services.provinces_service import get_provinces_name_asc_paginated

logger = get_logger(__name__)

provinces_api_bp = Blueprint(
    "api-provinces",
    __name__,
    url_prefix="/provinces",
    description="Operaciones para provincias",
)


@provinces_api_bp.get("/")
@provinces_api_bp.doc(operationId="getAllProvinces")
@provinces_api_bp.arguments(PaginationRequestSchema, location="query")
@provinces_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
@provinces_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
@provinces_api_bp.response(HTTPStatus.OK, ProvincesListResponseSchema)
def get_all_provinces(args):
    """
    Obtener todas las provincias disponibles con paginación.
    """

    provinces = get_provinces_name_asc_paginated(**args)
    return {
        "data": provinces.items,
        "meta": {
            "page": provinces.page,
            "per_page": provinces.per_page,
            "total": provinces.total,
        },
    }
