from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileRequired, FileSize
from wtforms import StringField, TextAreaField, BooleanField, HiddenField, FileField
from wtforms.validators import DataRequired, Length, Optional

from src.web.utils.form_filters import strip_or_none, converter_builder


class SiteImageForm(FlaskForm):
    """
    Formulario anidado para una imagen del sitio.
    """

    class Meta:
        csrf = False  # Deshabilitar CSRF para sub-formularios

    image_file = FileField(
        "Archivo de Imagen",
        validators=[
            FileRequired(message="La imagen es obligatoria"),
            FileAllowed(
                ["jpg", "jpeg", "png", "webp"],
                "Solo se permiten imágenes (JPG, PNG o WEBP)",
            ),
            FileSize(
                max_size=5 * 1024 * 1024, message="El archivo no puede superar los 5MB"
            ),
        ],
    )

    title = StringField(
        "Título",
        filters=[strip_or_none],
        validators=[
            DataRequired(message="El título es obligatorio"),
            Length(max=100, message="El título no puede superar los 100 caracteres"),
        ],
    )

    # No sé por qué, si lo llamo `description` se rompe.
    desc = TextAreaField(
        "Descripción (opcional)",
        filters=[strip_or_none],
        validators=[
            Optional(),
            Length(
                max=255, message="La descripción no puede superar los 255 caracteres"
            ),
        ],
    )

    is_cover = BooleanField("Usar como portada")

    order = HiddenField(filters=[converter_builder(int)])
