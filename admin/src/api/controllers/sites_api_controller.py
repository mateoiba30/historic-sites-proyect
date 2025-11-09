from flask.views import MethodView
from flask_smorest import Blueprint

from src.api.schemas.sites_schemas import (
    SiteQueryArgsSchema,
    SiteSchema,
    SitesListResponseSchema,
    PaginationMetaSchema,
)
from src.core.services.sites.sites_service import get_sites_filtered

sites_api_bp = Blueprint(
    "api_sites",
    __name__,
    url_prefix="/sites",
    description="Operaciones para sitios históricos",
)


@sites_api_bp.route("/")
class Sites(MethodView):
    @sites_api_bp.arguments(SiteQueryArgsSchema, location="query")
    @sites_api_bp.response(200, SitesListResponseSchema)
    def get(self, args):
        """
        Obtener un listado de sitios históricos filtrado y paginado.
        """
        # Los args ya vienen con los tipos correctos gracias al esquema
        # Filtrar page_size ya que el servicio no lo acepta (usa variable de entorno)
        sites = get_sites_filtered(**args)

        return {
            "data": sites.items,
            "meta": {
                "page": sites.page,
                "per_page": sites.per_page,
                "total": sites.total,
            },
        }
