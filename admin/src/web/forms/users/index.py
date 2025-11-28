from flask_wtf import FlaskForm
from wtforms import SelectField, StringField
from wtforms.validators import Length


class FilterUsersForm(FlaskForm):
    email = StringField(
        "Correo",
        validators=[
            Length(max=200, message="El correo no puede superar los 200 caracteres")
        ],
    )

    is_blocked = SelectField(
        "Estado",
        choices=[
            ("all", "Todos"),
            ("true", "Bloqueados"),
            ("false", "No bloqueados"),
        ],
        default="all",
    )

    role_id = SelectField(
        "Rol",
        choices=[
            ("all", "Todos"),
            ("1", "Administrador"),
            ("2", "Editor"),
            ("3", "Moderador"),
            ("4", "Públicos"),
        ],
        default="all",
    )

    order_by = SelectField(
        "Ordenar por",
        choices=[
            ("created_at:desc", "Más Recientes"),
            ("created_at:asc", "Más Antiguos"),
        ],
        default="created_at:desc",
    )
