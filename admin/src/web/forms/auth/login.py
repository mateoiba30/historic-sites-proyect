from flask_wtf import FlaskForm
from wtforms import EmailField, PasswordField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError

from src.web.utils.form_filters import strip_or_none


class LoginForm(FlaskForm):
    email = EmailField(
        "Correo",
        filters=[strip_or_none],
        validators=[
            DataRequired(message="El correo es obligatorio"),
            Email(message="Ingrese un correo válido"),
            Length(max=200, message="El correo no puede superar los 200 caracteres"),
        ],
    )

    password = PasswordField(
        "Contraseña",
        filters=[strip_or_none],
        validators=[
            DataRequired(message="La contraseña es obligatoria"),
            Length(
                max=128, message="La contraseña no puede superar los 128 caracteres"
            ),
        ],
    )
