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
    class Meta:
        model = User
        load_instance = True
        include_relationships = False
        fields = ("id", "email", "first_name", "last_name", "role")

    role = ma.fields.Nested(RoleSchema, dump_only=True)
