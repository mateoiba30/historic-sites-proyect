from flask_smorest import Blueprint
from http import HTTPStatus
from flask import abort
from src.api.schemas.provinces_schemas import (
    ProvincesListResponseSchema,
    ErrorResponseSchema,
)
from src.core.utils.logging_config import get_logger
from src.core.services.provinces_service import get_provinces_name_asc

logger = get_logger(__name__)

provinces_api_bp = Blueprint(
    "api-provinces",
    __name__,
    url_prefix="/provinces",
    description="Operaciones para provincias",
)


@provinces_api_bp.get("/")
@provinces_api_bp.doc(operationId="getAllProvinces")
@provinces_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
@provinces_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
@provinces_api_bp.response(HTTPStatus.OK, ProvincesListResponseSchema)
def get_all_provinces():
    """
    Obtener todas las provincias disponibles.
    """

    provinces = get_provinces_name_asc()
    if not provinces:
        abort(
            HTTPStatus.INTERNAL_SERVER_ERROR, description="An unexpected error occurred"
        )
    return {"data": provinces}
