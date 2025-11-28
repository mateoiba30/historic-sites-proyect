from flask_wtf import FlaskForm
from wtforms import (
    DateField,
    SelectField,
)
from wtforms.validators import Optional

from src.core.models.site_events import SiteEventTypes
from src.core.services.users_service import get_users_ids_by_site_id
from src.web.utils.form_filters import converter_builder


class FilterSiteEventsForm(FlaskForm):
    event_type = SelectField(
        "Tipo de evento",
        choices=[
            ("", "Todos los tipos de evento"),
            (SiteEventTypes.CREATE.value, "Crear"),
            (SiteEventTypes.UPDATE.value, "Actualizar"),
            (SiteEventTypes.DELETE.value, "Eliminar"),
            (SiteEventTypes.RESTORE.value, "Restaurar"),
            (SiteEventTypes.CHANGE_NAME.value, "Cambiar nombre"),
            (
                SiteEventTypes.CHANGE_SHORT_DESCRIPTION.value,
                "Cambiar descripción corta",
            ),
            (
                SiteEventTypes.CHANGE_FULL_DESCRIPTION.value,
                "Cambiar descripción completa",
            ),
            (
                SiteEventTypes.CHANGE_CONSERVATION_STATUS.value,
                "Cambiar estado de conservación",
            ),
            (
                SiteEventTypes.CHANGE_INAUGURATION_DATE.value,
                "Cambiar fecha de inauguración",
            ),
            (SiteEventTypes.CHANGE_CATEGORY.value, "Cambiar categoría"),
            (SiteEventTypes.CHANGE_CITY.value, "Cambiar ciudad"),
            (SiteEventTypes.CHANGE_PROVINCE.value, "Cambiar provincia"),
            (SiteEventTypes.CHANGE_VISIBLE.value, "Cambiar visibilidad"),
            (SiteEventTypes.CHANGE_TAGS.value, "Cambiar tags"),
            (SiteEventTypes.CHANGE_IMAGES.value, "Cambiar imágenes"),
            (SiteEventTypes.CHANGE_COORDINATES.value, "Cambiar coordenadas"),
        ],
        coerce=converter_builder(SiteEventTypes),
    )

    user_id = SelectField(
        "Usuario",
        choices=[],
        coerce=converter_builder(int),
    )

    date_from = DateField(
        "Fecha de registro desde", validators=[Optional()], format="%Y-%m-%d"
    )

    date_to = DateField(
        "Fecha de registro hasta", validators=[Optional()], format="%Y-%m-%d"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Populate user choices
        from flask import request

        # Get site_id from the URL parameters
        site_id = request.view_args.get("site_id", 0)
        self.user_id.choices = [("", "Todos los usuarios")] + [
            (user.id, f"{user.first_name} {user.last_name}")
            for user in get_users_ids_by_site_id(site_id)
        ]
