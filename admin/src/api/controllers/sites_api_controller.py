from flask.views import MethodView
from flask_smorest import Blueprint
from http import HTTPStatus

from flask import abort

from src.api.schemas.sites_schemas import (
    SitesRequestSchema,
    SiteSchema,
    SitesListResponseSchema,
    SiteInsertArgsSchema,
    SiteFavouriteRequestSchema,
    ErrorResponseSchema,
    SiteViewRequestSchema,
    MessageResponseSchema,
)
from src.core.services.sites.sites_service import (
    get_sites_filtered,
    get_site_by_id,
    create_site,
    add_site_to_favourites,
    remove_site_from_favourites,
    get_user_favourite_sites,
)
from src.core.services.sites.site_views_service import mark_viewed_site
from src.api.decorators.jwt_decorators import jwt_protected
from flask_jwt_extended import current_user
from src.core.models.sites import ConservationStatus
from src.core.utils.logging_config import get_logger

logger = get_logger(__name__)

sites_api_bp = Blueprint(
    "api-sites",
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
    @sites_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.OK, SiteSchema)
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
    @sites_api_bp.arguments(SitesRequestSchema, location="query")
    @sites_api_bp.response(HTTPStatus.BAD_REQUEST, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.OK, SitesListResponseSchema)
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
    @jwt_protected(sites_api_bp)
    @sites_api_bp.arguments(SiteInsertArgsSchema, location="json")
    @sites_api_bp.response(HTTPStatus.BAD_REQUEST, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.CREATED, SiteSchema)
    def post(self, data):
        """
        Crear un nuevo sitio histórico.
        """
        data["conservation_status"] = ConservationStatus(data["conservation_status"])

        site = create_site(**data, user_id=1, api_call=True)
        if not site:
            abort(500, description="An unexpected error occurred")
        return site


@sites_api_bp.put("/<int:site_id>/favourite")
class SiteFavourite(MethodView):
    @jwt_protected(sites_api_bp)
    @sites_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.NO_CONTENT)
    def put(self, site_id):
        """
        Marcar un sitio histórico como favorito.
        """
        site = get_site_by_id(site_id)
        if not site:
            abort(404, description="Site not found")

        added = add_site_to_favourites(site_id, current_user.id)
        if not added:
            abort(500, description="An unexpected error occurred")
        return {"message": "Site marked as favourite"}, HTTPStatus.NO_CONTENT


@sites_api_bp.delete("/<int:site_id>/favourite")
class SiteFavouriteDelete(MethodView):
    @jwt_protected(sites_api_bp)
    @sites_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.NO_CONTENT)
    def delete(self, site_id):
        """
        Desmarcar un sitio histórico como favorito.
        """

        site = get_site_by_id(site_id)
        if not site:
            abort(404, description="Site not found")

        removed = remove_site_from_favourites(site_id, current_user.id)
        if not removed:
            abort(500, description="An unexpected error occurred")
        return {"message": "Site removed from favourites"}, HTTPStatus.NO_CONTENT


@sites_api_bp.get("/me/favourites")
class SitesFavouriteRequest(MethodView):
    @jwt_protected(sites_api_bp)
    @sites_api_bp.arguments(SiteFavouriteRequestSchema, location="query")
    @sites_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.OK, SitesListResponseSchema)
    def get(self, args):
        """
        Obtener los sitios favoritos de un usuario.
        """

        sites = get_user_favourite_sites(current_user.id, **args)
        return {
            "data": sites.items,
            "meta": {
                "page": sites.page,
                "per_page": sites.per_page,
                "total": sites.total,
            },
        }


@sites_api_bp.get("/<int:site_id>/views")
class SiteViewInsert(MethodView):
    @sites_api_bp.arguments(SiteViewRequestSchema, location="query")
    @sites_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
    @sites_api_bp.response(HTTPStatus.CREATED, MessageResponseSchema)
    def get(self, args, site_id):
        """
        Marca una nueva view para un site, si esta existe simplemente se ignora
        """
        # Verificar que el sitio existe
        if not get_site_by_id(site_id):
            abort(404, description="Site not found")

        # Marcar el sitio como visto
        view = mark_viewed_site(site_id=site_id, fingerprint=args["fingerprint"])
        if not view:
            abort(500, description="An error has occurred")

        return {"message": "Site view registered successfully"}, HTTPStatus.CREATED
