from src.web.controllers.auth_controller import auth_bp
from src.web.controllers.sites.site_images_controller import site_images_bp
from src.web.controllers.sites.sites_controller import sites_bp
from src.web.controllers.tags_controller import tags_bp
from src.web.controllers.users_controller import users_bp
from src.web.controllers.feature_flags_controller import feature_flags_bp
from src.web.controllers.reviews_controller import reviews_bp


def register_web_blueprints(app):
    app.register_blueprint(auth_bp)

    sites_bp.register_blueprint(site_images_bp)
    app.register_blueprint(sites_bp)

    app.register_blueprint(tags_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(feature_flags_bp)
    app.register_blueprint(reviews_bp)
