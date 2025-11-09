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
            abort(404, description="Site not found")
        return site


@sites_api_bp.route("/")
class Sites(MethodView):
    @sites_api_bp.arguments(SitesQueryArgsSchema, location="query")
    @sites_api_bp.response(200, SiteSchema)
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
        site = create_site(**data, images=None, user_id=1)
        if not site:
            abort(500, description="Failed to create site")
        return site
