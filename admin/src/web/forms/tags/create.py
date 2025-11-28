from flask_wtf import FlaskForm
from wtforms.fields.simple import StringField
from wtforms.validators import Length, ValidationError

from src.core.services.tags_service import name_exists


class CreateTagForm(FlaskForm):
    name = StringField(
        "Nombre",
        validators=[
            Length(max=50, message="El tag no puede superar los 50 caracteres"),
            Length(min=3, message="El tag debe contener al menos 3 caracteres"),
        ],
    )

    def validate_name(self, field):
        if name_exists(field.data):
            msg = "Ya existe un tag con ese nombre"
            raise ValidationError(msg)
