from flask import g, request, abort
from src.core.services.feature_flags_services import get_flag
from src.core.services.auth_service import is_authenticated, current_user


def feature_flag_middlewares(app):
   
    @app.before_request
    def check_admin_maintenance():
        EXCEPTIONS_PATHS = ["/static/", "/auth/"]
        flag = get_flag("admin_maintenance_mode")
        print(current_user())
        if (
            not (flag and flag.is_active) or
            (is_authenticated() and g.user.is_sysadmin) or
            (any(request.path.startswith(p) for p in EXCEPTIONS_PATHS)) or
            (request.path == "/")
        ):
            return
        return abort(503, description= flag.maintenance_message)
            

