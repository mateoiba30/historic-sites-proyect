import marshmallow as ma
from marshmallow import validate
from src.core.models.sites import ConservationStatus


class SiteImageSchema(ma.Schema):
    id = ma.fields.Int()
    image_url = ma.fields.Str(
        required=True,
        validate=validate.Length(
            max=255, error="Image URL must not exceed 255 characters"
        ),
    )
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


class SiteSchema(ma.Schema):
    id = ma.fields.Int()
    name = ma.fields.Str()
    short_description = ma.fields.Str()
    description = ma.fields.Str()
    city = ma.fields.Str()
    province = ma.fields.Str()
    country = ma.fields.Str()
    lat = ma.fields.Float()
    lon = ma.fields.Float()
    tags = ma.fields.List(ma.fields.Str())
    state_of_conservation = ma.fields.Str()
    images = ma.fields.List(ma.fields.Nested(SiteImageSchema))
    inserted_at = ma.fields.DateTime()
    updated_at = ma.fields.DateTime()

    @ma.pre_dump
    def transform_data(self, data, **kwargs):
        """Transforma los datos del modelo Site al formato esperado por el esquema"""
        # Si el objeto es un Site de SQLAlchemy, convertir a diccionario
        if hasattr(data, "full_description") and hasattr(data, "conservation_status"):
            # Transformar las imágenes a un array de diccionarios
            images_list = []
            if hasattr(data, "images") and data.images:
                for image in data.images:
                    images_list.append(
                        {
                            "id": image.id,
                            "image_url": image.image_url,
                            "title": image.title,
                            "description": image.description,
                            "is_cover": image.is_cover,
                            "order": image.order,
                        }
                    )

            site_dict = {
                "id": data.id,
                "name": data.name,
                "short_description": data.short_description,
                "description": data.full_description,  # Mapear full_description a description
                "city": data.city,
                "province": (
                    data.province.slug if data.province else None
                ),  # Extraer nombre de la provincia
                "country": "AR",  # Campo no disponible en el modelo
                "lat": data.lat,  # Propiedad del modelo
                "lon": data.lng,  # Propiedad lng mapeada a lon
                "tags": (
                    [tag.name for tag in data.tags] if data.tags else []
                ),  # Extraer nombres de tags
                "state_of_conservation": (
                    data.conservation_status.value if data.conservation_status else None
                ),  # Extraer valor del enum
                "images": images_list,  # Lista de imágenes transformadas
                "inserted_at": data.created_at,  # Mapear created_at a inserted_at
                "updated_at": data.updated_at,
            }
            return site_dict
        # Si ya es un diccionario, retornarlo sin modificar
        return data


class SitesQueryArgsSchema(ma.Schema):
    name = ma.fields.Str(required=False)
    description = ma.fields.Str(required=False)
    city = ma.fields.Str(required=False)
    province = ma.fields.Int(
        required=False, allow_none=True
    )  # Convertido a Int para coincidir con el servicio
    tags = ma.fields.List(
        ma.fields.Int(), required=False
    )  # Convertido a List[Int] para coincidir con el servicio
    order_by = ma.fields.Str(required=False)

    lat = ma.fields.Float(required=False, allow_none=True)
    lon = ma.fields.Float(required=False, allow_none=True)
    radius = ma.fields.Float(required=False, allow_none=True)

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


class PaginationMetaSchema(ma.Schema):
    page = ma.fields.Int(required=True)
    per_page = ma.fields.Int(required=True)
    total = ma.fields.Int(required=True)


class SitesListResponseSchema(ma.Schema):
    data = ma.fields.List(ma.fields.Nested(SiteSchema), required=True)
    meta = ma.fields.Nested(PaginationMetaSchema, required=True)


class ErrorDetailSchema(ma.Schema):
    """Esquema para los detalles del error"""

    code = ma.fields.Str(required=True)
    message = ma.fields.Str(required=True)


class ErrorResponseSchema(ma.Schema):
    """Esquema para respuestas de error"""

    error = ma.fields.Nested(ErrorDetailSchema, required=True)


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
