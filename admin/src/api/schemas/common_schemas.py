import marshmallow as ma
from marshmallow import validate

#
# ERRORES:


class ErrorDetailSchema(ma.Schema):
    """Esquema para los detalles del error."""

    code = ma.fields.Str(required=True)
    message = ma.fields.Str(required=True)
    details = ma.fields.Dict(required=False, allow_none=True)


class ErrorResponseSchema(ma.Schema):
    """Esquema para respuestas de error."""

    error = ma.fields.Nested(ErrorDetailSchema, required=True)


#
# PAGINACIÓN:


class PaginationMetaSchema(ma.Schema):
    page = ma.fields.Int(required=True)
    per_page = ma.fields.Int(required=True)
    total = ma.fields.Int(required=True)


class PaginationRequestSchema(ma.Schema):
    """Esquema para peticiones paginadas."""

    page = ma.fields.Int(
        load_default=1,
        validate=validate.Range(min=1, error="Page must be greater than 0"),
    )
    per_page = ma.fields.Int(
        load_default=10,
        validate=validate.Range(
            min=1, max=100, error="Per page must be between 1 and 100"
        ),
    )


#
# MENSAJES:


class MessageResponseSchema(ma.Schema):
    """Esquema para respuestas con mensaje simple."""

    message = ma.fields.Str(required=True)
