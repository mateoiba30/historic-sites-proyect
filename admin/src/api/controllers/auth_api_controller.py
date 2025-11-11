from flask import redirect, request, url_for, current_app, make_response
from flask_jwt_extended import current_user, jwt_required
from flask_smorest import Blueprint, abort

from src.api.schemas.user_schemas import CurrentUserSchema
from src.core.services.jwt_service import create_user_access_token
from src.core.services.users_service import get_user_by_email, create_public_user
from src.core.services import oatuh_google_service

auth_api_bp = Blueprint(
    "api-auth",
    __name__,
    url_prefix="/auth",
    description="Operaciones para autenticación con OAuth2",
)


@auth_api_bp.get('/google/login')
def google_login():
    """Redirigir al usuario a la pantalla de inicio de sesión de Google"""
    return redirect(oatuh_google_service.get_request_uri())


@auth_api_bp.get('/google/callback')
@auth_api_bp.response(200, CurrentUserSchema)
def google_callback():
    """
    Gestionar el callback de inicio de sesión de Google.

    Obtiene la información del usuario desde OAuth, crea una entrada para el usuario en la BD (si no existe) y
    establece las cookies HTTP only con el JWT access token.
    """

    userinfo = oatuh_google_service.get_user_info_from_callback_code(request.args.get("code"))

    # You want to make sure their email is verified. The user authenticated with Google, authorized your app,
    # and now you've verified their email through Google!:
    if not userinfo.get("email_verified"):
        abort(400, message="El correo electrónico no está verificado por Google o no está disponible.")

    email = userinfo["email"]
    user = get_user_by_email(email)

    if not user:
        user = create_public_user(email, userinfo["given_name"], userinfo["family_name"])
    elif user.is_blocked or not user.is_active:
        abort(403, message="La cuenta de usuario está bloqueada o inactiva")

    access_token = create_user_access_token(user)

    response = make_response(CurrentUserSchema().dump(user), 200)

    # Set tokens in HTTP_ONLY secure cookies
    response.set_cookie(
        "access_token_cookie",
        access_token,
        max_age=60 * 60,  # 1 hour
        httponly=True,
        secure=current_app.config.get("JWT_COOKIE_SECURE", True),
        samesite="Lax"
    )

    return response

    # TODO: generar access_token y refresh_token con cookies HTTP_ONLY. Enviar
    # Etapa 1: access_token
    # Etapa 2: refresh_token
    # Etapa 3: registro de tokens válidos


@auth_api_bp.get('/logout')
def logout():
    # logout_user()
    return redirect(url_for("index"))

@auth_api_bp.get('/me')
@jwt_required()
@auth_api_bp.response(200, CurrentUserSchema)
def me():
    return current_user
