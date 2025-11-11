from flask.views import MethodView
from flask_smorest import Blueprint

from flask import abort, g

from src.api.schemas.sites_schemas import (
    SitesQueryArgsSchema,
    SiteSchema,
    SitesListResponseSchema,
    ErrorResponseSchema,
    SiteInsertArgsSchema,
)
from src.core.services.sites.sites_service import (
    get_sites_filtered,
    get_site_by_id,
    create_site,
)
from src.core.models.sites import ConservationStatus
from src.core.services.auth_service import is_authenticated
from src.core.utils.logging_config import get_logger

logger = get_logger(__name__)

sites_api_bp = Blueprint(
    "api_sites",
    __name__,
    url_prefix="/sites",
    description="Operaciones para sitios históricos",
)


@sites_api_bp.errorhandler(422)
def handle_validation_error(error):
    """Maneja errores de validación de Marshmallow"""

    # Extraer los mensajes, eliminando el nivel "json" si existe
    messages = error.data.get("messages", {})
    if "json" in messages:
        # Si hay un nivel "json", usar su contenido directamente
        details = messages["json"]
    else:
        # Si no hay nivel "json", usar los mensajes directamente
        details = messages

    return {
        "error": {
            "code": "invalid_data",
            "message": "Invalid input data",
            "details": details,
        }
    }, 400


# IMPORTANTE: La ruta más específica debe ir ANTES de la ruta genérica
@sites_api_bp.route("/<int:site_id>")
class Site(MethodView):
    @sites_api_bp.response(200, SiteSchema)
    def get(self, site_id):
        """
        Obtener un sitio histórico por su ID.
        """
        site = get_site_by_id(site_id)
        if not site:
            abort(404, description="Site not found")
        return site


@sites_api_bp.route("/")
class Sites(MethodView):
    @sites_api_bp.arguments(SitesQueryArgsSchema, location="query")
    @sites_api_bp.response(200, SitesListResponseSchema)
    def get(self, args):
        """
        Obtener un listado de sitios históricos filtrado y paginado.
        """
        # Los args ya vienen con los tipos correctos gracias al esquema

        sites = get_sites_filtered(**args)
        return {
            "data": sites.items,
            "meta": {
                "page": sites.page,
                "per_page": sites.per_page,
                "total": sites.total,
            },
        }


@sites_api_bp.post("/")
class SiteInsert(MethodView):
    @sites_api_bp.arguments(SiteInsertArgsSchema, location="json")
    @sites_api_bp.response(201, SiteSchema)
    def post(self, data):
        """
        Crear un nuevo sitio histórico.
        """
        data["conservation_status"] = ConservationStatus(data["conservation_status"])

        site = create_site(**data, user_id=1, api_call=True)
        if not site:
            abort(500, description="An unexpected error occurred")
        return site
