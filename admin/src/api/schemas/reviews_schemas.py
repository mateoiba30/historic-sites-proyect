import marshmallow as ma
from marshmallow import validate


class ReviewCreateSchema(ma.Schema):
    id = ma.fields.Int(required=True)
    site_id = ma.fields.Int(required=True)
    rating = ma.fields.Int(
        required=True,
        validate=validate.OneOf([1, 2, 3, 4, 5], error="Must be between 1 and 5")
    )
    comment = ma.fields.Str(required=False, allow_none=True, load_default="")
    inserted_at = ma.fields.DateTime(required=True)
    updated_at = ma.fields.DateTime(required=True)

    class Meta:
        ordered = True


class ReviewSchema(ma.Schema):
    id = ma.fields.Int(required=True)
    site_id = ma.fields.Int(required=True)
    rating = ma.fields.Int(
        required=True,
        validate=validate.OneOf([1, 2, 3, 4, 5], error="Rating must be between 1 and 5")
    )
    comment = ma.fields.Str(required=False, allow_none=True)
    inserted_at = ma.fields.DateTime(required=True)
    updated_at = ma.fields.DateTime(required=True)

    class Meta:
        ordered = True

    @ma.pre_dump
    def transform_data(self, data, **kwargs):
        """Transforma los datos del modelo Review al formato esperado por el esquema"""
        if hasattr(data, "status"):
            review_dict = {
                "id": data.id,
                "site_id": data.site_id,
                "rating": data.rating,
                "comment": data.content,  # Mapear content a comment
                "inserted_at": data.created_at,  # Mapear created_at a inserted_at
                "updated_at": data.updated_at,
            }
            return review_dict
        return data

