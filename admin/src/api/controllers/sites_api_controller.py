from flask.views import MethodView
from flask_smorest import Blueprint

from src.api.schemas.sites_schemas import SiteQueryArgsSchema, SiteSchema

sites_api_bp = Blueprint(
    "api_sites",
    __name__,
    url_prefix="/sites",
    description="Operaciones para sitios históricos",
)


@sites_api_bp.route("/")
class Sites(MethodView):
    @sites_api_bp.arguments(SiteQueryArgsSchema, location="query")
    @sites_api_bp.response(200, SiteSchema(many=True))
    def get(self, args):
        """
        Obtener un listado de sitios históricos filtrado y paginado.
        """

        return None
