from flask_cors import CORS
from flask_smorest import Api

api = Api()


def api_init(app):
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
    app.config["OPENAPI_SWAGGER_UI_CONFIG"] = {
        "displayOperationId": True,
    }

    # Definir el esquema de seguridad para OpenAPI/Swagger UI
    # Esto le dice a Swagger que las rutas protegidas requieren una cookie.
    app.config["OPENAPI_SECURITY_SCHEMES"] = {
        "cookieAuth": {
            "type": "apiKey",
            "in": "cookie",
            "name": "access_token_cookie",  # Nombre de la cookie de acceso de JWT
        }
    }

    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": [
                    "http://localhost:5173",
                    "https://grupo27.proyecto2025.linti.unlp.edu.ar",
                ]
            }
        },
        supports_credentials=True,
    )

    api.init_app(app)
