def register_custom_jinja_filters(app):
    @app.template_filter("extract")
    def extract(value):
        if not isinstance(value, dict):
            return ""
        return " ".join(f'{k}="{v}"' for k, v in value.items())
