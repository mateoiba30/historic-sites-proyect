import marshmallow as ma
from marshmallow import validate
from src.core.models.sites import ConservationStatus
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from src.core.models.sites import Site
from src.core.models.provinces import Province
from src.core.models.tags import Tag


class SiteImageSchema(ma.Schema):
    id = ma.fields.Int()
    image_url = ma.fields.Method("get_presigned_url", deserialize="load_image_url")
    title = ma.fields.Str(
        required=True,
        validate=validate.Length(max=100, error="Title must not exceed 100 characters"),
    )
    description = ma.fields.Str(
        required=False,
        allow_none=True,
        validate=validate.Length(
            max=255, error="Description must not exceed 255 characters"
        ),
    )
    is_cover = ma.fields.Bool(required=False, load_default=False)
    order = ma.fields.Int(required=False, load_default=0)

    def get_presigned_url(self, obj):
        """Obtiene la URL pre-firmada de la imagen"""
        return obj.presigned_image_url

    def load_image_url(self, value):
        """Carga la URL de la imagen al crear/actualizar"""
        if not value or len(value) > 255:
            raise ma.ValidationError("Image URL must not exceed 255 characters")
        return value


class ProvinceSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Province
        load_instance = True
        include_relationships = False
        fields = ("slug",)


class TagSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Tag
        load_instance = True
        include_relationships = False
        fields = ("name",)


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

    province = ma.fields.Method("get_province_slug", dump_only=True)
    tags = ma.fields.List(ma.fields.Nested(TagSchema), dump_only=True)
    images = ma.fields.List(ma.fields.Nested(SiteImageSchema), dump_only=True)
    lat = ma.fields.Method("get_lat", dump_only=True)
    lon = ma.fields.Method("get_lng", dump_only=True)
    rating_avg = ma.fields.Method("get_rating_avg", dump_only=True)
    rating_amount = ma.fields.Method("get_rating_amount", dump_only=True)
    cover_image_url = ma.fields.Method("get_cover_image_url", dump_only=True)

    def get_province_slug(self, obj):
        """Obtiene el slug de la provincia"""
        return obj.province.slug if obj.province else None

    def get_lat(self, obj):
        """Obtiene la latitud usando la propiedad del modelo"""
        return obj.lat

    def get_lng(self, obj):
        """Obtiene la longitud usando la propiedad del modelo"""
        return obj.lng

    def get_rating_avg(self, obj):
        """Obtiene el promedio de rating del sitio"""
        return obj.rating_avg

    def get_rating_amount(self, obj):
        """Obtiene la cantidad de reseñas del sitio"""
        return obj.rating_amount

    def get_cover_image_url(self, obj):
        """Obtiene la URL pre-firmada de la imagen de portada"""
        if obj.cover_image:
            return obj.cover_image.presigned_image_url
        return None


class PaginationMetaSchema(ma.Schema):
    page = ma.fields.Int(required=True)
    per_page = ma.fields.Int(required=True)
    total = ma.fields.Int(required=True)


class SitesRequestSchema(ma.Schema):
    name = ma.fields.Str(required=False)
    description = ma.fields.Str(required=False)
    city = ma.fields.Str(required=False)
    province = ma.fields.Int(
        required=False, allow_none=True
    )  # Convertido a Int para coincidir con el servicio
    tags = ma.fields.List(
        ma.fields.Int(), required=False
    )  # Convertido a List[Int] para coincidir con el servicio
    order_by = ma.fields.Str(
        required=False,
        validate=validate.OneOf(
            ["rating-5-1", "rating-1-5", "latest", "oldest", "most_viewed", "name_asc", "name_desc"],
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


class SiteInsertArgsSchema(ma.Schema):
    name = ma.fields.Str(
        required=True,
        validate=validate.Length(max=128, error="Name must not exceed 128 characters"),
    )
    short_description = ma.fields.Str(
        required=True,
        validate=validate.Length(
            max=255, error="Short description must not exceed 255 characters"
        ),
    )
    full_description = ma.fields.Str(required=True)
    conservation_status = ma.fields.Str(
        required=True,
        validate=validate.OneOf(
            [status.value for status in ConservationStatus],
            error=f"Must be one of: {', '.join([status.value for status in ConservationStatus])}",
        ),
    )
    inauguration_date = ma.fields.Int(required=True)
    category_id = ma.fields.Int(required=True)
    is_visible = ma.fields.Bool(required=True)
    tags_ids = ma.fields.List(
        ma.fields.Int(),
        required=True,
        validate=validate.Length(min=1, error="At least one tag is required"),
    )
    lat = ma.fields.Float(
        required=True,
        validate=validate.Range(
            min=-90, max=90, error="Latitude must be between -90 and 90"
        ),
    )
    lng = ma.fields.Float(
        required=True,
        validate=validate.Range(
            min=-180, max=180, error="Longitude must be between -180 and 180"
        ),
    )
    province_id = ma.fields.Int(required=True)
    city = ma.fields.Str(
        required=True,
        validate=validate.Length(max=128, error="City must not exceed 128 characters"),
    )
    images = ma.fields.List(
        ma.fields.Nested(SiteImageSchema),
        required=False,
        load_default=[],
    )


class SitesListResponseSchema(ma.Schema):
    data = ma.fields.List(ma.fields.Nested(SiteSchema), required=True)
    meta = ma.fields.Nested(PaginationMetaSchema, required=True)


class ErrorDetailSchema(ma.Schema):
    """Esquema para los detalles del error"""

    code = ma.fields.Str(required=True)
    message = ma.fields.Str(required=True)
    details = ma.fields.Dict(required=False, allow_none=True)


class ErrorResponseSchema(ma.Schema):
    """Esquema para respuestas de error"""

    error = ma.fields.Nested(ErrorDetailSchema, required=True)


class SiteViewRequestSchema(ma.Schema):
    """Esquema para la petición de marcar un sitio como visto"""

    fingerprint = ma.fields.Str(
        required=True,
        validate=validate.Length(
            min=1, max=255, error="Fingerprint must be between 1 and 255 characters"
        ),
    )


class MessageResponseSchema(ma.Schema):
    """Esquema para respuestas con mensaje simple"""

    message = ma.fields.Str(required=True)
