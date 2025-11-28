import marshmallow as ma
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema, auto_field

from src.core.models.users import User


class CurrentUserSchema(SQLAlchemyAutoSchema):
    """Schema para representar al usuario actual."""

    class Meta:
        model = User
        load_instance = True
        include_relationships = False
        fields = ("id", "email", "first_name", "last_name")

    id = auto_field(required=True, dump_only=True)


class NextURLQuerySchema(ma.Schema):
    """Schema para el parámetro de redirección 'next'."""

    next = ma.fields.Str(
        required=False,
        load_default="/",
    )

    @ma.validates("next")
    def validate_next_url(self, value, **_kwargs):
        """Valida que la URL de redirección sea relativa para prevenir Open Redirect."""
        if not value.startswith("/"):
            msg = "La ruta 'next' debe empezar con /"
            raise ma.ValidationError(msg)
