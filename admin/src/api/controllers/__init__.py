def register_api_blueprints(api):

    api_blueprints = [
    ]

    for bp in api_blueprints:
        # Todos los blueprints se registran con el prefijo "/api" para evitar conflictos
        # con las rutas del portal de administración:
        api.register_blueprint(bp, url_prefix=f"/api{bp.url_prefix}")
