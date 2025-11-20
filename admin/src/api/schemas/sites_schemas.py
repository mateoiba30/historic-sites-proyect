import marshmallow as ma
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema, auto_field
from marshmallow import validate

from src.api.schemas.common_schemas import PaginationMetaSchema
from src.core.models.sites import Site, ConservationStatus
from src.core.models.site_images import SiteImage
from src.core.models.tags import Tag


class SiteImageSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = SiteImage
        load_instance = True
        include_relationships = False
        fields = ("id", "title", "description", "is_cover", "order", "image_url")

    id = auto_field(required=True)
    title = auto_field(required=True)
    description = auto_field(required=True)
    is_cover = auto_field(required=True)
    order = auto_field(required=True)
    image_url = ma.fields.String(
        attribute="presigned_image_url", dump_only=True, required=True
    )


class TagSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Tag
        load_instance = True
        include_relationships = False
        fields = ("name", "slug", "id")


class SiteSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Site
        load_instance = True
        include_relationships = False
        fields = (
            "id",
            "name",
            "short_description",
            "full_description",
            "city",
            "province",
            "lat",
            "lon",
            "tags",
            "conservation_status",
            "images",
            "created_at",
            "updated_at",
            "rating_avg",
            "rating_amount",
            "cover_image_url",
        )

    # Hay que marcarlos como required manualmente:
    id = ma.fields.Integer(dump_only=True, required=True)
    created_at = ma.fields.DateTime(dump_only=True, required=True)
    updated_at = ma.fields.DateTime(dump_only=True, required=True)

    # Relaciones:
    tags = ma.fields.List(ma.fields.Nested(TagSchema), dump_only=True, required=True)
    images = ma.fields.List(
        ma.fields.Nested(SiteImageSchema), dump_only=True, required=True
    )
    province = ma.fields.String(
        attribute="province.slug", dump_only=True, required=True
    )

    # Propiedades:
    lat = ma.fields.Float(dump_only=True, required=True)
    lon = ma.fields.Float(attribute="lng", dump_only=True, required=True)
    rating_avg = ma.fields.Float(dump_only=True, required=True)
    rating_amount = ma.fields.Integer(dump_only=True, required=True)
    cover_image_url = ma.fields.String(dump_only=True, required=True)


class SitesRequestSchema(ma.Schema):
    name_or_description = ma.fields.Str(required=False)
    city = ma.fields.Str(required=False)
    province = ma.fields.Int(required=False, allow_none=True)
    tags = ma.fields.List(ma.fields.Int(), required=False)
    order_by = ma.fields.Str(
        required=False,
        validate=validate.OneOf(
            [
                "rating-5-1",
                "rating-1-5",
                "latest",
                "oldest",
                "most_viewed",
                "name_asc",
                "name_desc",
            ],
            error="Must be one of: rating-5-1, rating-1-5, latest, oldest, most_viewed, name_asc, name_desc",
        ),
    )
    lat = ma.fields.Float(required=False, allow_none=True)
    lon = ma.fields.Float(required=False, allow_none=True)
    radius = ma.fields.Float(required=False, allow_none=True)
    favorite = ma.fields.Bool(required=False, load_default=False)
    page = ma.fields.Int(
        load_default=1,
        validate=validate.Range(min=1, error="Must be greater than 0"),
    )
    per_page = ma.fields.Int(
        load_default=10,
        validate=validate.Range(min=1, max=100, error="Must be between 1 and 100"),
    )

    class Meta:
        unknown = ma.EXCLUDE


class SiteFavouriteRequestSchema(ma.Schema):
    page = ma.fields.Int(
        required=True,
        validate=validate.Range(min=1, error="Page must be greater than 0"),
    )
    per_page = ma.fields.Int(
        required=True,
        validate=validate.Range(
            min=1, max=100, error="Per page must be between 1 and 100"
        ),
    )


class SitesListResponseSchema(ma.Schema):
    data = ma.fields.List(ma.fields.Nested(SiteSchema), required=True)
    meta = ma.fields.Nested(PaginationMetaSchema, required=True)


class SiteViewRequestSchema(ma.Schema):
    """Esquema para la petición de marcar un sitio como visto"""

    fingerprint = ma.fields.Str(
        required=True,
        validate=validate.Length(
            min=1, max=255, error="Fingerprint must be between 1 and 255 characters"
        ),
    )


class CheckIfSiteIsFavoriteSchema(ma.Schema):
    """Esquema para la petición que indica si un sitio es favorito o no"""

    is_favorite = ma.fields.Bool(required=True, dump_only=True)
