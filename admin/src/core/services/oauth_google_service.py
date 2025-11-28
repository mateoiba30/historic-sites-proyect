import json
import requests
from flask import request, current_app, url_for

from oauthlib.oauth2 import WebApplicationClient


def get_google_oauth_client():
    return WebApplicationClient(current_app.config.get("GOOGLE_CLIENT_ID"))


def get_request_uri():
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
    )

    # Parse the tokens!:
    client.parse_request_body_response(json.dumps(token_response.json()))

    # Now that you have tokens (yay) let's find and hit the URL from Google that gives you the user's profile
    # information, including their Google profile image and email:
    userinfo_endpoint = google_provider_cfg["userinfo_endpoint"]
    uri, headers, body = client.add_token(userinfo_endpoint)
    userinfo_response = requests.get(uri, headers=headers, data=body)

    return userinfo_response.json()


def get_google_provider_cfg():
    return requests.get(
        "https://accounts.google.com/.well-known/openid-configuration"
    ).json()
