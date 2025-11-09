import marshmallow as ma

class SiteSchema(ma.Schema):
    id = ma.fields.Int()
    title = ma.fields.Str()


class SiteQueryArgsSchema(ma.Schema):
    title = ma.fields.Str()
