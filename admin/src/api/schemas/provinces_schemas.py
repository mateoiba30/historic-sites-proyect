import marshmallow as ma
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from src.core.models.provinces import Province


class ErrorDetailSchema(ma.Schema):
    """Esquema para los detalles del error"""

    code = ma.fields.Str(required=True)
    message = ma.fields.Str(required=True)
    details = ma.fields.Dict(required=False, allow_none=True)


class ErrorResponseSchema(ma.Schema):
    """Esquema para respuestas de error"""

    error = ma.fields.Nested(ErrorDetailSchema, required=True)


class FullProvinceSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Province
        load_instance = True
        include_relationships = False
        fields = (
            "id",
            "name",
            "slug",
            "created_at",
            "updated_at",
        )


class ProvincesListResponseSchema(ma.Schema):
    """Esquema para la lista de provincias"""

    data = ma.fields.List(ma.fields.Nested(FullProvinceSchema), required=True)
