import marshmallow as ma
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from src.core.models.tags import Tag


class ErrorDetailSchema(ma.Schema):
    """Esquema para los detalles del error"""

    code = ma.fields.Str(required=True)
    message = ma.fields.Str(required=True)
    details = ma.fields.Dict(required=False, allow_none=True)


class ErrorResponseSchema(ma.Schema):
    """Esquema para respuestas de error"""

    error = ma.fields.Nested(ErrorDetailSchema, required=True)


class FullTagSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Tag
        load_instance = True
        include_relationships = False
        fields = ("id", "name", "slug", "created_at", "updated_at", "is_active")


class TagsListResponseSchema(ma.Schema):
    """Esquema para la lista de tags"""

    data = ma.fields.List(ma.fields.Nested(FullTagSchema), required=True)
