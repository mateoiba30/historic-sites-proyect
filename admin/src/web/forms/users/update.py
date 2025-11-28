from flask_wtf import FlaskForm
from wtforms import EmailField, StringField, PasswordField, SelectField
from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    EqualTo,
    ValidationError,
    Optional,
)
from src.core.utils.db import db
from src.core.models.roles import Role
from src.core.services.users_service import get_user_by_email


class UpdateUserForm(FlaskForm):
    email = EmailField(
        "Correo",
        validators=[
            DataRequired(message="El correo es obligatorio"),
            Email(message="Ingrese un correo válido"),
            Length(max=200, message="El correo no puede superar los 200 caracteres"),
        ],
    )

    first_name = StringField(
        "Nombre",
        validators=[
            DataRequired(message="El nombre es obligatorio"),
            Length(
                min=2, max=200, message="El nombre debe tener entre 2 y 200 caracteres"
            ),
        ],
    )

    last_name = StringField(
        "Apellido",
        validators=[
            DataRequired(message="El apellido es obligatorio"),
            Length(
                min=2,
                max=200,
                message="El apellido debe tener entre 2 y 200 caracteres",
            ),
        ],
    )

    password = PasswordField(
        "Contraseña",
        validators=[
            Optional(),
            Length(
                min=8,
                max=128,
                message="La contraseña debe tener entre 8 y 128 caracteres",
            ),
        ],
        description="Dejar vacío para mantener la contraseña actual",
    )

    confirm_password = PasswordField(
        "Confirmar contraseña",
        validators=[
            Optional(),
            EqualTo("password", message="Las contraseñas no coinciden"),
        ],
    )

    role = SelectField(
        "Rol",
        choices=[
            ("", "-- seleccione una opción --"),
            ("admin", "Administrador"),
            ("editor", "Editor"),
            ("moderator", "Moderador"),
            # ("public_user", "Público"),
        ],
        default="",
        validators=[
            DataRequired(message="El rol es obligatorio"),
        ],
    )

    def __init__(self, user=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def validate_email(self, field):
        """Verifica que el email no exista ya en la base de datos (excepto para el usuario actual)"""
        if self.user and field.data == self.user.email:
            return  # El email no cambió, no hay problema

        existing = get_user_by_email(field.data)
        if existing:
            raise ValidationError("El email ya está registrado")

    def validate_role(self, field):
        """Verifica que el rol exista realmente en la base de datos"""
        role = db.session.query(Role).filter_by(name=field.data).first()
        if not role:
            raise ValidationError("El rol seleccionado no es válido")
        # Guarda el objeto para usarlo desde la ruta
        field.role_obj = role

    def validate_password(self, field):
        """Valida que si se proporciona una contraseña, también se proporcione la confirmación"""
        if field.data and not self.confirm_password.data:
            raise ValidationError("Debe confirmar la nueva contraseña")
