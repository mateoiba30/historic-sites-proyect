from flask import redirect, request, url_for, jsonify
from flask_smorest import Blueprint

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
def google_callback():
    """
    Gestionar el callback de inicio de sesión de Google.

    Obtiene la información del usuario desde OAuth, crea una entrada para el usuario en la BD (si no existe) y
    establece las cookies HTTP only con el JWT access token.

    ---

    TODO: refresh y registro de tokens válidos.
    """

    # Get authorization code Google sent back to you
    userinfo = oatuh_google_service.get_user_info_from_callback_code(request.args.get("code"))

    # You want to make sure their email is verified. The user authenticated with Google, authorized your app,
    # and now you've verified their email through Google!
    if not userinfo.get("email_verified"):
        return "User email not available or not verified by Google.", 400

    email = userinfo["email"]

    user = get_user_by_email(email)
    if not user:
        user = create_public_user(email, userinfo["given_name"], userinfo["family_name"])

    return {
        "user": user.__repr__(),
    }

    # TODO: generar access_token y refresh_token con cookies HTTP_ONLY. Enviar
    # Etapa 1: access_token
    # Etapa 2: refresh_token
    # Etapa 3: registro de tokens válidos



@auth_api_bp.get('logout')
def logout():
    # logout_user()
    return redirect(url_for("index"))
