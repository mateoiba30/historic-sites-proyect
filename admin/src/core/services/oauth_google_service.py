import json

import requests
from flask import current_app, request, url_for
from oauthlib.oauth2 import WebApplicationClient

# Timeout para operaciones con Google OAuth (en segundos)
GOOGLE_OAUTH_TIMEOUT_SEC = 10


class GoogleOAuthError(Exception):
    """Excepción personalizada para errores de OAuth con Google."""


def get_google_oauth_client():
    """
    Crea y retorna un cliente OAuth2 para Google.

    Returns:
        WebApplicationClient: Cliente OAuth2 configurado con el Client ID de Google.
    """
    return WebApplicationClient(current_app.config.get("GOOGLE_CLIENT_ID"))


def get_request_uri():
    """
    Genera la URI para iniciar el flujo de autenticación con Google.

    Raises:
        GoogleOAuthError: si hay un error al obtener la configuración de Google.
    """
    # Find out what URL to hit for Google login:
    google_provider_cfg = get_google_provider_cfg()
    authorization_endpoint = google_provider_cfg["authorization_endpoint"]

    # Use library to construct the request for Google login and provide
    # scopes that let you retrieve user's profile from Google:
    client = get_google_oauth_client()
    return client.prepare_request_uri(
        authorization_endpoint,
        redirect_uri=url_for("api-auth.google_callback", _external=True),
        scope=["openid", "email", "profile"],
    )


def get_user_info_from_callback_code(code):
    """
    Obtiene la información del usuario desde Google OAuth usando el código de autorización.

    Args:
        code: código de autorización recibido en el callback.

    Returns:
        dict: información del usuario obtenida de Google.

    Raises:
        GoogleOAuthError: si hay un error en el proceso de autenticación.
    """
    try:
        # Find out what URL to hit to get tokens that allow you to ask for things on behalf of a user:
        google_provider_cfg = get_google_provider_cfg()
        token_endpoint = google_provider_cfg["token_endpoint"]

        # Prepare and send a request to get tokens!:
        client = get_google_oauth_client()
        token_url, headers, body = client.prepare_token_request(
            token_endpoint,
            authorization_response=request.url,
            redirect_url=request.base_url,
            code=code,
        )

        token_response = requests.post(
            token_url,
            headers=headers,
            data=body,
            auth=(
                current_app.config.get("GOOGLE_CLIENT_ID"),
                current_app.config.get("GOOGLE_CLIENT_SECRET"),
            ),
            timeout=GOOGLE_OAUTH_TIMEOUT_SEC,
        )

        token_response.raise_for_status()

        # Parse the tokens!:
        client.parse_request_body_response(json.dumps(token_response.json()))

        # Now that you have tokens (yay) let's find and hit the URL from Google that gives you the user's profile
        # information, including their Google profile image and email:
        userinfo_endpoint = google_provider_cfg["userinfo_endpoint"]
        uri, headers, body = client.add_token(userinfo_endpoint)

        userinfo_response = requests.get(
            uri,
            headers=headers,
            data=body,
            timeout=GOOGLE_OAUTH_TIMEOUT_SEC,
        )

        userinfo_response.raise_for_status()

        return userinfo_response.json()

    except requests.exceptions.Timeout as e:
        raise GoogleOAuthError("Timeout al comunicarse con Google OAuth") from e
    except requests.exceptions.ConnectionError as e:
        raise GoogleOAuthError("Error de conexión con Google OAuth") from e
    except requests.exceptions.HTTPError as e:
        raise GoogleOAuthError(
            f"Error HTTP al obtener información del usuario: {e.response.status_code}"
        ) from e
    except (KeyError, json.JSONDecodeError) as e:
        raise GoogleOAuthError(
            f"Error al procesar la respuesta de Google: {e!s}"
        ) from e
    except Exception as e:
        raise GoogleOAuthError(
            f"Error inesperado en el proceso de autenticación: {e!s}"
        ) from e


def get_google_provider_cfg():
    """
    Obtiene la configuración del proveedor OpenID de Google.

    Returns:
        dict: Configuración del proveedor.

    Raises:
        GoogleOAuthError: Si hay un error al obtener la configuración.
    """
    try:
        response = requests.get(
            "https://accounts.google.com/.well-known/openid-configuration",
            timeout=GOOGLE_OAUTH_TIMEOUT_SEC,
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout as e:
        raise GoogleOAuthError(
            "Timeout al obtener la configuración de Google OAuth"
        ) from e
    except requests.exceptions.ConnectionError as e:
        raise GoogleOAuthError(
            "Error de conexión al obtener la configuración de Google OAuth"
        ) from e
    except requests.exceptions.HTTPError as e:
        raise GoogleOAuthError(
            f"Error HTTP al obtener la configuración: {e.response.status_code}"
        ) from e
    except json.JSONDecodeError as e:
        raise GoogleOAuthError(
            "Error al decodificar la respuesta de configuración de Google"
        ) from e
    except Exception as e:
        raise GoogleOAuthError(
            f"Error inesperado al obtener la configuración: {e!s}"
        ) from e
