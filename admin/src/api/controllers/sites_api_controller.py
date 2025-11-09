from flask.views import MethodView
from flask_smorest import Blueprint

from src.api.schemas.sites_schemas import (
    SitesQueryArgsSchema,
    SiteSchema,
    SitesListResponseSchema,
    ErrorResponseSchema,
)
from src.core.services.sites.sites_service import get_sites_filtered, get_site_by_id
from flask_smorest import abort as smorest_abort

sites_api_bp = Blueprint(
    "api_sites",
    __name__,
    url_prefix="/sites",
    description="Operaciones para sitios históricos",
)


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
            smorest_abort(404, error={"code": "not_found", "message": "Site not found"})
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
