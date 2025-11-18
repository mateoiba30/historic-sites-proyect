import marshmallow as ma
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema

from src.core.models.users import User
from src.core.models.roles import Role


class RoleSchema(SQLAlchemyAutoSchema):
    """Schema para Role"""

    class Meta:
        model = Role
        load_instance = True
        include_relationships = False
        fields = ("name",)


class CurrentUserSchema(SQLAlchemyAutoSchema):
    """Schema para representar al usuario actual"""

    class Meta:
        model = User
        load_instance = True
        include_relationships = False
        fields = ("id", "email", "first_name", "last_name", "role")

    role = ma.fields.Nested(RoleSchema, dump_only=True)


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
            raise ma.ValidationError("La ruta 'next' debe empezar con /")
