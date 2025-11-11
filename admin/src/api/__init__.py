from src.api.controllers import register_api_blueprints
from src.api.utils.api import api, api_init
from src.api.utils.jwt import jwt_init
from src.core.utils.csrf import csrf


def create_api(app):
    # Initializers:
    api_init(app)
    jwt_init(app)

    # Registers:
    register_api_blueprints(api)

    # Excluir todos los blueprints de la API de la verificación CSRF
    # Después de registrar los blueprints, los marcamos como exentos
    for blueprint_name, blueprint in app.blueprints.items():
        if blueprint_name.startswith("api-"):
            csrf.exempt(blueprint)

    return api
