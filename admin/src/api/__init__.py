from flask_smorest import Api

from src.api.controllers import register_api_blueprints


def create_api(app):
    app.config["API_TITLE"] = "histori.ar"
    app.config["API_VERSION"] = "v1"
    app.config["OPENAPI_VERSION"] = "3.0.2"

    # Configuración de la documentación:
    # https://flask-smorest.readthedocs.io/en/latest/openapi.html#serve-the-openapi-documentation
    app.config["OPENAPI_URL_PREFIX"] = "/api"
    app.config["OPENAPI_JSON_PATH"] = "/docs/openapi.json"
    app.config["OPENAPI_SWAGGER_UI_PATH"] = "/docs"
    app.config["OPENAPI_SWAGGER_UI_URL"] = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"

    api = Api(app)

    register_api_blueprints(api)

    return api
