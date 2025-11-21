import marshmallow as ma
from marshmallow import validate
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema, auto_field
from numpy.lib.recfunctions import require_fields

from src.api.schemas.user_schemas import CurrentUserSchema
from src.core.models.reviews import Review
from src.api.schemas.common_schemas import PaginationMetaSchema


class CreateReviewSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Review
        fields = (
            "rating",
            "content",
        )

    rating = auto_field(
        validate=validate.Range(min=1, max=5, error="Debe ser un entero entre 1 y 5"),
    )


class UpdateReviewSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Review
        fields = (
            "rating",
            "content",
        )

    rating = auto_field(
        validate=validate.Range(min=1, max=5, error="Debe ser un entero entre 1 y 5"),
    )


class ReviewRequestSchema(ma.Schema):
    page = ma.fields.Int(load_default=1, validate=validate.Range(min=1))
    per_page = ma.fields.Int(load_default=10, validate=validate.Range(min=1, max=100))
    order_by = ma.fields.Str(load_default="created_at")
    order_type = ma.fields.Str(
        load_default="desc", validate=validate.OneOf(["asc", "desc"])
    )

    class Meta:
        ordered = True


class PartialReviewSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Review
        load_instance = True
        include_relationships = False
        fields = (
            "id",
            "rating",
            "content",
            "created_at",
            "user",
        )

    id = auto_field(dump_only=True, required=True)
    status = auto_field(dump_only=True, required=True)
    created_at = ma.fields.DateTime(dump_only=True, required=True)
    user = ma.fields.Nested(CurrentUserSchema, dump_only=True, required=True)


class FullReviewSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Review
        load_instance = True
        include_relationships = False
        fields = (
            "id",
            "rating",
            "content",
            "status",
            "rejection_reason",
            "created_at",
            "site_id",
        )

    id = auto_field(dump_only=True, required=True)
    status = auto_field(dump_only=True, required=True)
    created_at = ma.fields.DateTime(dump_only=True, required=True)
    site_id = ma.fields.Int(dump_only=True, required=True)


class ReviewsListResponseSchema(ma.Schema):
    data = ma.fields.List(ma.fields.Nested(PartialReviewSchema), required=True)
    meta = ma.fields.Nested(PaginationMetaSchema, required=True)

    class Meta:
        ordered = True


class UserReviewsListResponseSchema(ma.Schema):
    data = ma.fields.List(ma.fields.Nested(FullReviewSchema), required=True)
    meta = ma.fields.Nested(PaginationMetaSchema, required=True)

    class Meta:
        ordered = True
