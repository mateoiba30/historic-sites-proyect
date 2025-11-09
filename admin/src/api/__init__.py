from flask_smorest import Api

from src.api.controllers import register_api_blueprints
from src.core.utils.csrf import csrf


def create_api(app):
    app.config["API_TITLE"] = "histori.ar"
    app.config["API_VERSION"] = "v1"
    app.config["OPENAPI_VERSION"] = "3.0.2"

    # Configuración de la documentación:
    # https://flask-smorest.readthedocs.io/en/latest/openapi.html#serve-the-openapi-documentation
    app.config["OPENAPI_URL_PREFIX"] = "/api"
    app.config["OPENAPI_JSON_PATH"] = "/docs/openapi.json"
    app.config["OPENAPI_SWAGGER_UI_PATH"] = "/docs"
    app.config["OPENAPI_SWAGGER_UI_URL"] = (
        "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"
    )

    api = Api(app)

    register_api_blueprints(api)

    # Excluir todos los blueprints de la API de la verificación CSRF
    # Después de registrar los blueprints, los marcamos como exentos
    for blueprint_name, blueprint in app.blueprints.items():
        if blueprint_name.startswith("api_"):
            csrf.exempt(blueprint)

    return api
