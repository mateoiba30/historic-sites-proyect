from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    SelectField,
    DateField,
)
from wtforms.validators import Length, Optional
from src.web.utils.form_filters import converter_builder

from src.core.models.reviews import ReviewStatus
from src.core.services.sites.sites_service import get_active_sites


class FilterReviewsForm(FlaskForm):
    """Formulario de filtros para reseñas"""

    # Estado (Pendiente/Aprobada/Rechazada)
    status = SelectField(
        "Estado",
        choices=[
            ("", "Todos los estados"),
            (ReviewStatus.PENDING.value, "Pendiente"),
            (ReviewStatus.APPROVED.value, "Aprobada"),
            (ReviewStatus.REJECTED.value, "Rechazada"),
        ],
        default="",
    )

    # Sitio (selector)
    site_id = SelectField(
        "Sitio",
        choices=[],
        coerce=converter_builder(int),
        default="",
        validators=[Optional()],
    )

    # Calificación (rango 1-5)
    rating = SelectField(
        "Calificación",
        choices=[
            ("", "Todas las calificaciones"),
            ("5", "⭐⭐⭐⭐⭐ (5 estrellas)"),
            ("4", "⭐⭐⭐⭐ (4 estrellas)"),
            ("3", "⭐⭐⭐ (3 estrellas)"),
            ("2", "⭐⭐ (2 estrellas)"),
            ("1", "⭐ (1 estrella)"),
        ],
        default="",
    )

    # Fecha (rango desde/hasta)
    created_at_from = DateField(
        "Fecha desde", validators=[Optional()], format="%Y-%m-%d"
    )

    created_at_to = DateField("Fecha hasta", validators=[Optional()], format="%Y-%m-%d")

    # Usuario (email, texto)
    user_email = StringField(
        "Email de usuario",
        validators=[
            Optional(),
            Length(max=200, message="No puede tener más de 200 caracteres"),
        ],
    )

    # Ordenamiento
    order_by = SelectField(
        "Ordenar por",
        choices=[
            ("created_at", "Fecha de creación"),
            ("rating", "Calificación"),
            ("status", "Estado"),
            ("user_email", "Usuario"),
        ],
        default="created_at",
    )

    order_type = SelectField(
        "Tipo de orden",
        choices=[
            ("desc", "Descendente"),
            ("asc", "Ascendente"),
        ],
        default="desc",
    )

    def __init__(self, *args, **kwargs):
        super(FilterReviewsForm, self).__init__(*args, **kwargs)

        self.site_id.choices = [(0, "Todos los sitios")] + [
            (site.id, site.name) for site in get_active_sites()
        ]
