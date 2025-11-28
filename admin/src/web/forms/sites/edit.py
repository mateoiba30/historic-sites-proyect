from flask_wtf import FlaskForm
from wtforms import (
    SelectField,
    StringField,
    IntegerField,
    BooleanField,
    SelectMultipleField,
    TextAreaField,
    HiddenField,
)
from wtforms.validators import DataRequired, Length, Optional
from wtforms import ValidationError
from datetime import datetime
from src.core.models.sites import ConservationStatus
from src.core.services.tags_service import get_active_tags_name_asc
from src.core.services.site_categories_service import get_categories_name_asc
from src.core.services.provinces_service import get_provinces_name_asc
from src.web.utils.form_filters import strip_or_none, converter_builder, convert_or_none


class EditSiteForm(FlaskForm):
    name = StringField(
        "Nombre",
        filters=[strip_or_none],
        validators=[
            DataRequired(message="El nombre es obligatorio."),
            Length(max=128, message="El nombre no puede superar los 128 caracteres."),
        ],
    )

    short_description = StringField(
        "Descripción breve",
        filters=[strip_or_none],
        validators=[
            DataRequired(message="La descripción breve es obligatoria."),
            Length(
                max=255,
                message="La descripción breve no puede superar los 255 caracteres.",
            ),
        ],
    )

    full_description = TextAreaField(
        "Descripción completa",
        # filters=[strip_or_none], TODO: probar si esto deja saltos de línea en blanco
        validators=[
            DataRequired(message="La descripción completa es obligatoria."),
        ],
    )

    conservation_status = SelectField(
        "Estado de conservación",
        choices=[
            ("", "-- seleccione una opción --", {"disabled": True}),
            (ConservationStatus.GOOD.value, "Bueno"),
            (ConservationStatus.REGULAR.value, "Regular"),
            (ConservationStatus.POOR.value, "Malo"),
        ],
        default="",
        coerce=converter_builder(ConservationStatus),
        validators=[
            DataRequired(message="El estado de conservación es obligatorio."),
        ],
    )

    inauguration_date = IntegerField(
        "Año de inauguración",
        validators=[
            DataRequired(message="El año de inauguración es obligatorio."),
        ],
    )

    category_id = SelectField(
        "Categoría",
        choices=[],
        default="",
        coerce=converter_builder(int),
        validators=[
            DataRequired(message="La categoría es obligatoria."),
        ],
    )

    province_id = SelectField(
        "Provincia",
        choices=[],
        default="",
        coerce=converter_builder(int),
        validators=[
            DataRequired(message="Debés elegir una provincia."),
        ],
    )

    city = StringField(
        "Ciudad",
        filters=[strip_or_none],
        validators=[
            DataRequired(message="La ciudad es obligatoria."),
            Length(max=128, message="La ciudad no puede superar los 128 caracteres."),
        ],
    )

    is_visible = BooleanField("Es visible", default=False)

    tags_ids = SelectMultipleField(
        "Tags", coerce=converter_builder(int), choices=[], validators=[Optional()]
    )

    lat = HiddenField(
        filters=[converter_builder(float)],
        validators=[DataRequired(message="La ubicación es obligatoria")],
    )

    lng = HiddenField(
        filters=[converter_builder(float)],
        validators=[DataRequired(message="La ubicación es obligatoria")],
    )

    def __init__(self, *args, **kwargs):
        super(EditSiteForm, self).__init__(*args, **kwargs)

        self.category_id.choices = [
            ("", "-- seleccione una opción --", {"disabled": True})
        ] + [(cat.id, cat.name) for cat in get_categories_name_asc()]

        self.tags_ids.choices = [
            (tag.id, tag.name) for tag in get_active_tags_name_asc()
        ]

        self.province_id.choices = [
            ("", "-- seleccione una opción --", {"disabled": True})
        ] + [(prov.id, prov.slug) for prov in get_provinces_name_asc()]

    def validate_inauguration_date(self, field):
        if field.data > datetime.now().year:
            raise ValidationError(
                f"El año de inauguración no puede ser mayor al año actual."
            )
