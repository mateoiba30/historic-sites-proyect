from flask_wtf import FlaskForm
from wtforms import SelectField, StringField, IntegerField, BooleanField, SelectMultipleField, TextAreaField, HiddenField
from wtforms.validators import DataRequired, Length, Optional
from wtforms import ValidationError
from datetime import datetime
from src.core.models.sites import ConservationStatus
from src.core.services.tags_service import get_tags_name_asc
from src.core.services.site_categories_service import get_categories_name_asc


class CreateSiteForm(FlaskForm):
    name = StringField(
        'Nombre',
        validators=[
            DataRequired(message="El nombre es obligatorio."),
            Length(max=128, message="El nombre no puede superar los 128 caracteres."),
        ]
    )

    short_description = StringField(
        'Descripción breve',
        validators=[
            DataRequired(message="La descripción breve es obligatoria."),
            Length(max=255, message="La descripción breve no puede superar los 255 caracteres."),
        ]
    )

    full_description = TextAreaField(
        'Descripción completa',
        validators=[
            DataRequired(message="La descripción completa es obligatoria."),
        ]
    )

    conservation_status = SelectField(
        'Estado de conservación',
        choices=[
            ("", "-- seleccione una opción --", {"disabled": True}),
            (ConservationStatus.GOOD.value, 'Bueno'),
            (ConservationStatus.REGULAR.value, 'Regular'),
            (ConservationStatus.POOR.value, 'Pobre'),
        ],
        default='',
        validators=[
            DataRequired(message="Debe seleccionar un estado de conservación."),
        ]
    )

    inauguration_date = IntegerField(
        'Año de inauguración',
        validators=[
            DataRequired(message="El año de inauguración es obligatorio."),
        ]
    )

    category_id = SelectField(
        'Categoría',
        choices=[],
        default='',
        validators=[
            DataRequired(message="Debe seleccionar una categoría."),
        ]
    )

    is_visible = BooleanField('Es visible', default=False)

    tags_ids = SelectMultipleField(
        'Tags',
        choices=[],
        validators=[Optional()]
    )

    lat = HiddenField()

    lng = HiddenField()

    def __init__(self, *args, **kwargs):
        super(CreateSiteForm, self).__init__(*args, **kwargs)

        self.category_id.choices = [
            ("", "-- seleccione una opción --", {"disabled": True})
        ] + [(cat.id, cat.name) for cat in get_categories_name_asc()]

        self.tags_ids.choices = [(tag.id, tag.name) for tag in get_tags_name_asc()]

    def validate_inauguration_date(self, field):
        current_year = datetime.now().year
        if field.data > current_year:
            raise ValidationError(f"El año de inauguración no puede ser mayor al año actual.")
