from flask_wtf import FlaskForm
from wtforms.fields.simple import StringField
from wtforms.validators import Length, ValidationError
from src.core.services.tags_service import name_exists, generate_slug
from src.core.models.tags import Tag


class UpdateTagForm(FlaskForm):
    name = StringField(
        "Nombre",
        validators=[
            Length(max=50, message="El tag no puede superar los 50 caracteres"),
            Length(min=3, message="El tag debe contener al menos 3 caracteres"),
        ],
    )

    def __init__(self, *args, **kwargs):
        self.current_tag = kwargs.pop("current_tag")
        super().__init__(*args, **kwargs)

    def validate_name(self, field):
        new_slug = generate_slug(field.data)

        if self.current_tag and self.current_tag.slug == new_slug:
            # Si el slug no cambia, entonces no hay duplicado.
            return

        if name_exists(field.data):
            raise ValidationError("Ya existe un tag con ese nombre")
