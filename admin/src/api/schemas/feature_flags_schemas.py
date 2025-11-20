import marshmallow as ma


class FeatureFlagStatusSchema(ma.Schema):
    """Esquema para exponer el estado de un feature flag simple."""

    name = ma.fields.String(required=True)
    is_active = ma.fields.Boolean(required=True)
    maintenance_message = ma.fields.String(allow_none=True, required=True)
    updated_at = ma.fields.DateTime(allow_none=True)

