from flask import abort, g, request

from src.core.services.auth_service import is_authenticated
from src.core.services.feature_flags_services import get_flag


def feature_flag_middlewares(app):
    @app.before_request
    def check_admin_maintenance():
        exceptions_paths = ["/static/", "/auth/", "/api"]
        flag = get_flag("admin_maintenance_mode")
        if (
            not (flag and flag.is_active)
            or (is_authenticated() and g.user.is_sysadmin)
            or (request.path == "/")
            or (any(request.path.startswith(p) for p in exceptions_paths))
        ):
            return None
        return abort(503, description=flag.maintenance_message)
