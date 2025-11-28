import marshmallow as ma
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema

from src.api.schemas.common_schemas import PaginationMetaSchema
from src.core.models.tags import Tag


class FullTagSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Tag
        load_instance = True
        include_relationships = False
        fields = ("id", "name", "slug", "created_at", "updated_at", "is_active")


class TagsListResponseSchema(ma.Schema):
    """Esquema para la lista de tags."""

    data = ma.fields.List(ma.fields.Nested(FullTagSchema), required=True)
    meta = ma.fields.Nested(PaginationMetaSchema, required=True)
