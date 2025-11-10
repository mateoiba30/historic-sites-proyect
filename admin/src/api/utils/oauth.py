from os import getenv
from oauthlib.oauth2 import WebApplicationClient

google_oauth_client = WebApplicationClient(getenv("GOOGLE_CLIENT_ID"))
