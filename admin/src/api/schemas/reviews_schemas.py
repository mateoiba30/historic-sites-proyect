import marshmallow as ma
from marshmallow import validate


class ReviewCreateSchema(ma.Schema):
    rating = ma.fields.Int(
        required=True,
        validate=validate.OneOf([1, 2, 3, 4, 5], error="Must be between 1 and 5"),
    )
    content = ma.fields.Str(required=False, allow_none=True, load_default="")

    class Meta:
        ordered = True


class ReviewRequestSchema(ma.Schema):
    page = ma.fields.Int(load_default=1, validate=validate.Range(min=1))
    per_page = ma.fields.Int(load_default=10, validate=validate.Range(min=1, max=100))
    order_by = ma.fields.Str(load_default="created_at")
    order_type = ma.fields.Str(
        load_default="desc", validate=validate.OneOf(["asc", "desc"])
    )

    class Meta:
        ordered = True


class ReviewSchema(ma.Schema):
    id = ma.fields.Int(required=True)
    site_id = ma.fields.Int(required=True)
    rating = ma.fields.Int(
        required=True,
        validate=validate.OneOf(
            [1, 2, 3, 4, 5], error="Rating must be between 1 and 5"
        ),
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


class ReviewsPaginationMetaSchema(ma.Schema):
    page = ma.fields.Int(required=True)
    per_page = ma.fields.Int(required=True)
    total = ma.fields.Int(required=True)

    class Meta:
        ordered = True


class ReviewsListResponseSchema(ma.Schema):
    data = ma.fields.List(ma.fields.Nested(ReviewSchema), required=True)
    meta = ma.fields.Nested(ReviewsPaginationMetaSchema, required=True)

    class Meta:
        ordered = True
