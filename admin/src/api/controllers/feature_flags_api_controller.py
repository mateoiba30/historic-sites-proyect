from http import HTTPStatus

from flask_smorest import Blueprint

from src.api.schemas.common_schemas import ErrorResponseSchema
from src.api.schemas.feature_flags_schemas import FeatureFlagStatusSchema
from src.core.services import feature_flags_services
from src.core.utils.logging_config import get_logger

logger = get_logger(__name__)

feature_flags_api_bp = Blueprint(
    "api-feature-flags",
    __name__,
    url_prefix="/feature-flags",
    description="Operaciones para feature flags públicos",
)


@feature_flags_api_bp.get("/portal-maintenance")
@feature_flags_api_bp.doc(operationId="getPortalMaintenanceFlag")
@feature_flags_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
@feature_flags_api_bp.response(HTTPStatus.OK, FeatureFlagStatusSchema)
def get_portal_maintenance_flag():
    """
    Devuelve el estado del flag portal_maintenance_mode para el portal público.
    """

    flag = feature_flags_services.get_flag("portal_maintenance_mode")

    if not flag:
        logger.warning("portal_maintenance_mode flag not found when requested via API")
        return {
            "error": {"code": "not_found", "message": "Feature flag not found"}
        }, HTTPStatus.NOT_FOUND

    return {
        "name": flag.name,
        "is_active": flag.is_active,
        "maintenance_message": flag.maintenance_message,
        "updated_at": flag.updated_at,
    }, HTTPStatus.OK

