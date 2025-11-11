from flask_jwt_extended import JWTManager

from src.core.services.users_service import get_user_by_id

jwt = JWTManager()

def jwt_init(app):
    app.config["JWT_TOKEN_LOCATION"] = ["cookies"]
    app.config["JWT_COOKIE_SECURE"] = app.config.get("JWT_COOKIE_SECURE", True)


    # identity when creating JWTs and converts it to a JSON serializable format.
    @jwt.user_identity_loader
    def user_identity_lookup(user):
        return str(user.id)


    # Register a callback function that loads a user from your database whenever
    # a protected route is accessed. This should return any python object on a
    # successful lookup, or None if the lookup failed for any reason (for example
    # if the user has been deleted from the database).
    @jwt.user_lookup_loader
    def user_lookup_callback(_jwt_header, jwt_data):
        identity = jwt_data["sub"]
        return  get_user_by_id(identity)

    jwt.init_app(app)
