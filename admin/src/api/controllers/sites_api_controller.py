from flask_smorest import Blueprint
from http import HTTPStatus

from flask import abort

from src.api.schemas.sites_schemas import (
    SitesRequestSchema,
    SiteSchema,
    SitesListResponseSchema,
    SiteInsertArgsSchema,
    SiteFavouriteRequestSchema,
    SiteViewRequestSchema,
)
from src.api.schemas.common_schemas import ErrorResponseSchema, MessageResponseSchema
from src.core.services.sites.sites_service import (
    get_sites_filtered,
    get_site_by_id,
    create_site,
    add_site_to_favourites,
    remove_site_from_favourites,
    get_user_favourite_sites,
    is_user_favourite_site,
)
from src.core.services.sites.site_views_service import mark_viewed_site
from src.api.decorators.jwt_decorators import jwt_protected
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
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


@sites_api_bp.route("/<int:site_id>")
@sites_api_bp.doc(operationId="getSiteById")
@sites_api_bp.arguments(SiteViewRequestSchema, location="query")
@sites_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.OK, SiteSchema)
def get_by_id(args, site_id: int):
    """
    Obtener un sitio histórico por su ID.
    """

    site = get_site_by_id(site_id)
    if not site:
        abort(404, description="Site not found")

    view = mark_viewed_site(site_id=site_id, fingerprint=args["fingerprint"])
    if not view:
        abort(500, description="An error has occurred")
    return site


@sites_api_bp.route("/")
@sites_api_bp.doc(operationId="getAllSites")
@sites_api_bp.arguments(SitesRequestSchema, location="query")
@sites_api_bp.response(HTTPStatus.BAD_REQUEST, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.OK, SitesListResponseSchema)
def get_all(args):
    """
    Obtener un listado de sitios históricos filtrado y paginado.
    """
    # Los args ya vienen con los tipos correctos gracias al esquema
    
    # Verificar si el usuario está autenticado (opcional - no lanza error si no hay token)
    # get_jwt_identity() devuelve el user_id del token si existe, None si no hay token
    from flask import request
    logger.info(f"Cookies recibidas: {list(request.cookies.keys())}")
    
    # Verificar el valor de la cookie access_token_cookie
    access_token_cookie = request.cookies.get("access_token_cookie")
    if access_token_cookie:
        logger.info(f"Valor de access_token_cookie (primeros 50 chars): {access_token_cookie[:50]}...")
        logger.info(f"Formato del token (tiene puntos?): {'.' in access_token_cookie}")
        logger.info(f"Número de segmentos: {len(access_token_cookie.split('.'))}")
    
    try:
        verify_jwt_in_request(optional=True)
        jwt_identity = get_jwt_identity()
        is_authenticated = jwt_identity is not None
        # get_jwt_identity() devuelve el ID como string, lo convertimos a int
        user_id = int(jwt_identity) if jwt_identity else None
        logger.info(f"JWT Identity: {jwt_identity}, Authenticated: {is_authenticated}, User ID: {user_id}")
    except Exception as e:
        # Si hay algún error al verificar el token o convertir el ID, asumimos que no está autenticado
        logger.info(f"Error verificando JWT: {str(e)}")
        is_authenticated = False
        user_id = None
    # Extraer favorite de args y pasarlo junto con is_authenticated
    favorite = args.pop("favorite", False)
    
    sites = get_sites_filtered(
        **args, 
        only_visible_sites=True,
        favorite=favorite,
        user_id=user_id if is_authenticated else None
    )
    return {
        "data": sites.items,
        "meta": {
            "page": sites.page,
            "per_page": sites.per_page,
            "total": sites.total,
        },
    }


@sites_api_bp.post("/")
@jwt_protected(sites_api_bp)
@sites_api_bp.doc(operationId="createSite")
@sites_api_bp.arguments(SiteInsertArgsSchema, location="json")
@sites_api_bp.response(HTTPStatus.BAD_REQUEST, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.CREATED, SiteSchema)
def create(data):
    """
    Crear un nuevo sitio histórico.
    """
    data["conservation_status"] = ConservationStatus(data["conservation_status"])

    site = create_site(**data, user_id=1, api_call=True)
    if not site:
        abort(500, description="An unexpected error occurred")
    return site


@sites_api_bp.put("/favorites/<int:site_id>")
@jwt_protected(sites_api_bp)
@sites_api_bp.doc(operationId="addSiteToFavorites")
@sites_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.NO_CONTENT)
def add_to_favorites(site_id):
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


@sites_api_bp.delete("/favorites/<int:site_id>")
@jwt_protected(sites_api_bp)
@sites_api_bp.doc(operationId="removeSiteFromFavorites")
@sites_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.NO_CONTENT)
def remove_from_favorites(site_id):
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


@sites_api_bp.get("/favorites")
@sites_api_bp.doc(operationId="getFavoriteSites")
@jwt_protected(sites_api_bp)
@sites_api_bp.arguments(SiteFavouriteRequestSchema, location="query")
@sites_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.INTERNAL_SERVER_ERROR, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.OK, SitesListResponseSchema)
def get_favorites(args):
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


@sites_api_bp.get("/favorites/<int:site_id>/me")
@sites_api_bp.doc(operationId="checkIfSiteIsFavourite")
@jwt_protected(sites_api_bp)
@sites_api_bp.response(HTTPStatus.NOT_FOUND, ErrorResponseSchema)
@sites_api_bp.response(HTTPStatus.OK)
def check_if_favourite(site_id):
    """
    Verificar si un sitio histórico es favorito del usuario autenticado.
    """
    site = get_site_by_id(site_id)
    if not site:
        abort(404, description="Site not found")

    is_favourite = is_user_favourite_site(current_user.id, site_id)
    if is_favourite is None:
        abort(500, description="An unexpected error occurred")

    return {"status": is_favourite}, HTTPStatus.OK
