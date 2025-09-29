from src.web.controllers.login import login_bp
from src.web.controllers.sites_controller import sites_bp
from src.web.controllers.tags import tags_bp
from src.web.controllers.users import users_bp


def register_blueprints(app):
    app.register_blueprint(login_bp)
    app.register_blueprint(sites_bp)
    app.register_blueprint(tags_bp)
    app.register_blueprint(users_bp)