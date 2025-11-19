from http import HTTPStatus
from flask import redirect, request, make_response, Response, current_app
from flask_jwt_extended import (
    current_user,
    set_access_cookies,
    create_access_token,
    unset_access_cookies,
)
from flask_smorest import Blueprint, abort

from src.api.schemas.user_schemas import CurrentUserSchema, NextURLQuerySchema
from src.api.decorators.jwt_decorators import jwt_protected
from src.core.services.users_service import get_user_by_email, create_public_user
from src.core.services import oauth_google_service
from src.core.utils.logging_config import get_logger

logger = get_logger(__name__)


# [x] Etapa 1: access_token
# [ ] Etapa 2: refresh_token
# [ ] Etapa 3: registro de tokens válidos


auth_api_bp = Blueprint(
    "api-auth",
    __name__,
    url_prefix="/auth",
    description="Operaciones para autenticación con OAuth2",
)


@auth_api_bp.get("/google/login")
@auth_api_bp.doc(operationId="googleLogin")
@auth_api_bp.arguments(NextURLQuerySchema, location="query")
def google_login(args):
    """
    Redirigir al usuario a la pantalla de inicio de sesión de Google.

    El parámetro next permite definir la ruta a la que se redirige el usuario
    cuando finaliza el proceso de autenticación.
    """
    next_url = args["next"]
    google_auth_url = oauth_google_service.get_request_uri()
    response = make_response(redirect(google_auth_url))
    response.set_cookie("auth_next_redirect", next_url, max_age=300, httponly=True)
    return response


@auth_api_bp.get("/google/callback")
@auth_api_bp.doc(operationId="googleCallback")
@auth_api_bp.response(HTTPStatus.FOUND)
def google_callback():
    """
    Gestionar el callback de inicio de sesión de Google.

    Obtiene la información del usuario desde OAuth, crea una entrada para el
    usuario en la BD (si no existe), establece las cookies HTTP only con el
    JWT access token y redirecciona al home del portal web.
    """

    userinfo = oauth_google_service.get_user_info_from_callback_code(
        request.args.get("code")
    )

    # You want to make sure their email is verified. The user authenticated with Google, authorized your app,
    # and now you've verified their email through Google!:
    if not userinfo.get("email_verified"):
        abort(
            HTTPStatus.BAD_REQUEST,
            message="El correo electrónico no está verificado por Google o no está disponible.",
        )

    email = userinfo["email"]
    user = get_user_by_email(email)

    if not user:
        user = create_public_user(
            email, userinfo["given_name"], userinfo["family_name"]
        )
    elif user.is_blocked or not user.is_active:
        abort(HTTPStatus.FORBIDDEN, message="La cuenta está bloqueada o inactiva")

    access_token = create_access_token(identity=user)
    
    # Log para debug: verificar el formato del token generado
    logger.info(f"Token generado (primeros 50 chars): {access_token[:50]}...")
    logger.info(f"Token tiene puntos: {'.' in access_token}")
    logger.info(f"Número de segmentos: {len(access_token.split('.'))}")
    logger.info(f"Longitud total del token: {len(access_token)}")

    ###

    next_url = request.cookies.get("auth_next_redirect")
    base_url = current_app.config.get("PORTAL_BASE_URL")

    if next_url:
        final_redirect = f"{base_url.rstrip('/')}{next_url}"
    else:
        final_redirect = base_url

    response = make_response(redirect(final_redirect))
    set_access_cookies(response, access_token)

    if next_url:
        response.delete_cookie("auth_next_redirect")

    return response


@auth_api_bp.get("/logout")
@auth_api_bp.doc(operationId="logout")
@jwt_protected(auth_api_bp)
@auth_api_bp.response(HTTPStatus.NO_CONTENT)
def logout():
    """
    Cerrar sesión.

    Elimina las cookies de sesión.
    """
    response = Response(status=HTTPStatus.NO_CONTENT)
    unset_access_cookies(response)
    return response


@auth_api_bp.get("/me")
@auth_api_bp.doc(operationId="getCurrentUser")
@jwt_protected(auth_api_bp)
@auth_api_bp.response(HTTPStatus.OK, CurrentUserSchema)
def me():
    """
    Devuelve la información básica del usuario actual.
    """

    # Si el usuario está bloqueado o inactivo borra el token.
    if current_user.is_blocked or not current_user.is_active:
        response = make_response(
            {"message": "La cuenta está bloqueada o inactiva"}, HTTPStatus.FORBIDDEN
        )
        unset_access_cookies(response)
        return response

    return current_user
