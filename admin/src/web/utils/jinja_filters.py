def register_custom_jinja_filters(app):

    @app.template_filter('clsx')
    def clsx(classes):
        return " ".join([str(c) for c in classes if c])


    @app.template_filter("extract")
    def extract(value):
        if not isinstance(value, dict):
            return ""
        return " ".join(f'{k}="{v}"' for k, v in value.items())
