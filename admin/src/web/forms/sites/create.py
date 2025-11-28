from datetime import datetime

from flask_wtf import FlaskForm
from wtforms import (
    BooleanField,
    HiddenField,
    IntegerField,
    SelectField,
    SelectMultipleField,
    StringField,
    TextAreaField,
    ValidationError,
)
from wtforms.fields.form import FormField
from wtforms.fields.list import FieldList
from wtforms.validators import DataRequired, Length, Optional

from src.core.models.sites import ConservationStatus
from src.core.services.provinces_service import get_provinces_name_asc
from src.core.services.site_categories_service import get_categories_name_asc
from src.core.services.tags_service import get_active_tags_name_asc
from src.web.forms.sites.image import SiteImageForm
from src.web.utils.form_filters import converter_builder, strip_or_none


class CreateSiteForm(FlaskForm):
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

    images = FieldList(
        FormField(SiteImageForm),
        validators=[Length(min=1, max=10, message="Debes subir entre 1 y 10 imágenes")],
        min_entries=1,
        max_entries=10,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.category_id.choices = [
            ("", "-- seleccione una opción --", {"disabled": True})
        ] + [(cat.id, cat.name) for cat in get_categories_name_asc()]

        self.tags_ids.choices = [
            (tag.id, tag.name) for tag in get_active_tags_name_asc()
        ]

        self.province_id.choices = [
            ("", "-- seleccione una opción --", {"disabled": True})
        ] + [(prov.id, prov.slug) for prov in get_provinces_name_asc()]

        if len(self.images) < 1:
            self.images.append_entry()

        for i, image_form in enumerate(self.images):
            image_form.order.data = i + 1

    def validate_inauguration_date(self, field):
        if field.data > datetime.now().year:
            msg = "El año de inauguración no puede ser mayor al año actual."
            raise ValidationError(
                msg
            )

    def validate_images(self, field):
        """Valida la colección de imágenes para asegurar que solo una esté marcada como portada."""
        # La validación de cantidad (min=1, max=10) la hace el validador Length
        # La validación de archivos (tipo, tamaño) la hace SiteImageForm

        # Solo necesitamos validar la condición de 'portada'
        cover_count = 0
        if field.data:  # field.data es una lista de los datos de cada SiteImageForm
            for image_data in field.data:
                if image_data.get("is_cover"):
                    cover_count += 1

        if cover_count == 0:
            msg = "Debés marcar una imagen como portada."
            raise ValidationError(msg)

        if cover_count > 1:
            msg = "Solo puedes marcar una imagen como portada."
            raise ValidationError(msg)

        # TODO: validar order...
