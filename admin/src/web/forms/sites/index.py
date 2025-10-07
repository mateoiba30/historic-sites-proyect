from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    SelectField,
    DateField,
    BooleanField,
    SelectMultipleField,
)
from wtforms.validators import Length, Optional
from core.services.provinces_service import get_provinces_name_asc
from src.core.models.sites import ConservationStatus
from src.core.services.tags_service import get_active_tags_name_asc
from src.web.utils.form_filters import converter_builder


class FilterSitesForm(FlaskForm):
    city = StringField(
        "Ciudad",
        validators=[
            Optional(),
            Length(max=100, message="La ciudad no puede tener más de 100 caracteres"),
        ],
    )

    province = SelectField(
        "Provincia",
        choices=[],
        coerce=converter_builder(int),
        default=(0, "Todas las provincias"),
    )

    tags = SelectMultipleField(
        "Tags", choices=[], validators=[Optional()], coerce=converter_builder(int)
    )

    state = SelectField(
        "Estado de conservación",
        choices=[
            ("", "Todos los estados"),
            (ConservationStatus.GOOD.value, "Bueno"),
            (ConservationStatus.REGULAR.value, "Regular"),
            (ConservationStatus.POOR.value, "Malo"),
        ],
        default="",
    )

    inauguration_date = StringField(
        "Año de inauguración",
        validators=[
            Optional(),
            Length(max=4, message="El año debe tener 4 dígitos"),
        ],
    )

    finalization_date = StringField(
        "Año de finalización",
        validators=[
            Optional(),
            Length(max=4, message="El año debe tener 4 dígitos"),
        ],
    )

    visibility = SelectField(
        "Visibilidad",
        choices=[
            ("", "Todos"),
            ("true", "Visibles"),
            ("false", "Ocultos"),
        ],
        default="",
    )

    name_or_description = StringField(
        "Nombre o descripción",
        validators=[
            Optional(),
            Length(max=255, message="No puede tener más de 255 caracteres"),
        ],
    )

    registration_date_from = DateField(
        "Fecha de registro desde", validators=[Optional()], format="%Y-%m-%d"
    )

    registration_date_to = DateField(
        "Fecha de registro hasta", validators=[Optional()], format="%Y-%m-%d"
    )

    order_by = SelectField(
        "Ordenar por",
        choices=[
            ("name", "Nombre"),
            ("inauguration_date", "Inauguración"),
            ("city", "Ciudad"),
        ],
        default="name",
    )

    order_type = SelectField(
        "Tipo de orden",
        choices=[
            ("asc", "Ascendente"),
            ("desc", "Descendente"),
        ],
        default="asc",
    )

    def __init__(self, *args, **kwargs):
        super(FilterSitesForm, self).__init__(*args, **kwargs)

        # Populate tags choices
        self.tags.choices = [(tag.id, tag.name) for tag in get_active_tags_name_asc()]
        self.province.choices = [(0, "Todas las provincias")] + [
            (prov.id, prov.slug) for prov in get_provinces_name_asc()
        ]
