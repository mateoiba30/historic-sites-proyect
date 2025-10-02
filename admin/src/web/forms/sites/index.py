from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, DateField, BooleanField
from wtforms.validators import Length, Optional
from src.core.models.sites import ConservationStatus
from src.core.services.tags_service import get_tags_name_asc


class FilterSitesForm(FlaskForm):
    city = StringField(
        "Ciudad",
        validators=[
            Optional(),
            Length(max=100, message="La ciudad no puede tener más de 100 caracteres"),
        ]
    )

    province = SelectField(
        "Provincia",
        choices=[
            ("", "Todas las provincias"),
            ("Buenos Aires", "Buenos Aires"),
            ("Catamarca", "Catamarca"),
            ("Chaco", "Chaco"),
            ("Chubut", "Chubut"),
            ("Ciudad Autónoma de Buenos Aires", "Ciudad Autónoma de Buenos Aires"),
            ("Córdoba", "Córdoba"),
            ("Corrientes", "Corrientes"),
            ("Entre Ríos", "Entre Ríos"),
            ("Formosa", "Formosa"),
            ("Jujuy", "Jujuy"),
            ("La Pampa", "La Pampa"),
            ("La Rioja", "La Rioja"),
            ("Mendoza", "Mendoza"),
            ("Misiones", "Misiones"),
            ("Neuquén", "Neuquén"),
            ("Río Negro", "Río Negro"),
            ("Salta", "Salta"),
            ("San Juan", "San Juan"),
            ("San Luis", "San Luis"),
            ("Santa Cruz", "Santa Cruz"),
            ("Santa Fe", "Santa Fe"),
            ("Santiago del Estero", "Santiago del Estero"),
            ("Tierra del Fuego", "Tierra del Fuego"),
            ("Tucumán", "Tucumán"),
        ],
        default="Buenos Aires",
    )

    tags = SelectField(
        "Tags",
        choices=[("", "Todos los tags")],
        default="",
    )

    state = SelectField(
        "Estado de conservación",
        choices=[
            (ConservationStatus.GOOD.value, 'Bueno'),
            (ConservationStatus.REGULAR.value, 'Regular'),
            (ConservationStatus.BAD.value, 'Malo'),
        ],
        default="",
    )

    inauguration_date = StringField(
        "Año de inauguración",
        validators=[
            Optional(),
            Length(max=4, message="El año debe tener 4 dígitos"),
        ]
    )

    finalization_date = StringField(
        "Año de finalización",
        validators=[
            Optional(),
            Length(max=4, message="El año debe tener 4 dígitos"),
        ]
    )

    visibility = BooleanField(
        "Solo sitios visibles",
        default=False
    )

    name_or_description = StringField(
        "Nombre o descripción",
        validators=[
            Optional(),
            Length(max=255, message="No puede tener más de 255 caracteres"),
        ]
    )

    registration_date_from = DateField(
        "Fecha de registro desde",
        validators=[Optional()],
        format='%Y-%m-%d'
    )

    registration_date_to = DateField(
        "Fecha de registro hasta",
        validators=[Optional()],
        format='%Y-%m-%d'
    )

    order_by = SelectField(
        "Ordenar por",
        choices=[
            ("name", "Nombre"),
            ("inauguration_date", "Inauguración"),
            ("city", "Ciudad"),
        ],
        default="name"
    )

    order_type = SelectField(
        "Tipo de orden",
        choices=[
            ("asc", "Ascendente"),
            ("desc", "Descendente"),
        ],
        default="asc"
    )

    # def __init__(self, *args, **kwargs):
    #     super(FilterSitesForm, self).__init__(*args, **kwargs)
        
    #     # Populate tags choices
    #     self.tags.choices = [("", "Todos los tags")] + [
    #         (str(tag.id), tag.name) for tag in get_tags_name_asc()
    #     ]
