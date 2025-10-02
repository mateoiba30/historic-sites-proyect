from typing import Optional


def strip_or_none(value: Optional[str]) -> Optional[str]:
    """Elimina espacios en blanco o devuelve None si está vacío."""
    if value is None:
        return None
    value.strip()
    return value if value else None


def convert_or_none(type_constructor, value):
    """Convierte el valor usando constructor o devuelve None si está vacío o es inválido."""
    if value in (None, ''):
        return None
    try:
        return type_constructor(value)
    except (TypeError, ValueError):
        return None


def converter_builder(type_constructor):
    return lambda v: convert_or_none(type_constructor, v)
