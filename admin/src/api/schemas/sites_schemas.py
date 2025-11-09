import marshmallow as ma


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
    inserted_at = ma.fields.DateTime()
    updated_at = ma.fields.DateTime()


class SiteQueryArgsSchema(ma.Schema):
    name = ma.fields.Str(required=False)
    description = ma.fields.Str(required=False)
    city = ma.fields.Str(required=False)
    province = ma.fields.Str(required=False)
    tags = ma.fields.List(ma.fields.Str(), required=False)
    order_by = ma.fields.Str(required=False)

    lat = ma.fields.Float(required=False, allow_none=True)
    lon = ma.fields.Float(required=False, allow_none=True)
    radius = ma.fields.Float(required=False, allow_none=True)

    page = ma.fields.Int(load_default=1)
    page_size = ma.fields.Int(load_default=10)

    class Meta:
        unknown = ma.EXCLUDE


class PaginationMetaSchema(ma.Schema):
    page = ma.fields.Int(required=True)
    per_page = ma.fields.Int(required=True)
    total = ma.fields.Int(required=True)


class SitesListResponseSchema(ma.Schema):
    data = ma.fields.List(ma.fields.Nested(SiteSchema), required=True)
    meta = ma.fields.Nested(PaginationMetaSchema, required=True)
