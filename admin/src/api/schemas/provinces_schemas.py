import marshmallow as ma
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema

from src.api.schemas.common_schemas import PaginationMetaSchema
from src.core.models.provinces import Province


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
    """Esquema para la lista de provincias."""

    data = ma.fields.List(ma.fields.Nested(FullProvinceSchema), required=True)
    meta = ma.fields.Nested(PaginationMetaSchema, required=True)
