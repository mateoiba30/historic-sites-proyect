from flask_wtf import FlaskForm
from wtforms.fields.choices import SelectField
from wtforms.fields.simple import StringField, HiddenField
from wtforms.validators import Length, NumberRange, Optional


class FilterTagsForm(FlaskForm):
    name = StringField(
        "Nombre",
        validators=[
            Optional(),
            Length(max=50, message="El nombre no puede tener más de 50 caracteres"),
        ],
    )

    order_by = SelectField(
        "Ordenar por",
        choices=[
            ("created_at:desc", "Más Recientes"),
            ("created_at:asc", "Más Antiguos"),
            ("name:asc", "Alfabético (A-Z)"),
            ("name:desc", "Alfabético inverso (Z-A)"),
        ],
        default="name:asc",
    )
