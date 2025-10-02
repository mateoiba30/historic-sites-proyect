from os import getenv
from typing import Sequence

from slugify import slugify

from src.core.models.tags import Tag
from src.core.utils.db import db


# TODO: pensar que hacer con los slugs duplicados con tags inactivos
# Actualmente `slug_exists` tiene en cuenta los slugs inactivos, por lo que la creación y edición de tags puede fallar por duplicación con elementos que no están siendo utilizados.
# La solución más fácil que se me ocurre es simplemente hacer eliminaciones duras en lugar de blandas.
# La otra opción sería reactivar los tags desactivados en caso de haber una duplicación. Esto podría funcionar bien para el caso de la creación, pero genera un montón de otros inconvenientes con la edición.

def generate_slug(name: str) -> str:
    """Devuelve el slug para el nombre recibido por parámetro."""
    return slugify(
        text=name,
        lowercase=True,
        separator="-",
        regex_pattern=r"[^a-z0-9]+",  # quedarse solo con letras y números
    )


def slug_exists(slug: str) -> bool:
    """Devuelve `true` si existe un tag con el slug recibido por parámetro."""
    return db.session.query(Tag.id).filter_by(slug=slug).first() is not None


def name_exists(name: str) -> bool:
    """Devuelve `true` si existe un tag con el nombre recibido como parámetro (slugificado)"""
    return slug_exists(generate_slug(name))


def create_tag(name: str):
    """Crea un tag y su slug a partir del nombre recibido como parámetro"""
    slug = generate_slug(name)

    if slug_exists(slug):
        return False, 'No se pudo crear el tag porque ya existe un tag con un nombre similar'

    db.session.add(Tag(
        name=name,
        slug=generate_slug(name)
    ))
    db.session.commit()
    return True, 'Tag creado correctamente'


def update_tag(tag: Tag, name: str):
    if not tag or not tag.is_active:
        return False, 'El tag no existe o fue eliminado'

    slug = generate_slug(name)
    if slug != tag.slug and slug_exists(slug):
        return False, 'Ya existe un tag con nombre similar'

    tag.name = name
    tag.slug = slug
    db.session.commit()
    return True, 'Tag actualizado correctamente'


def soft_delete_tag(tag: Tag):
    """
    Marca un tag como inactivo (soft delete).
    La operación falla si el tag tiene sitios asociados.
    """
    if not tag or not tag.is_active:
        return False, 'El tag no existe o fue eliminado'

    tag.is_active = False
    db.session.commit()
    return True, 'Tag eliminado correctamente'


def get_tags_filtered(name: str = "", order_by: str = "name:asc", page: int = 1):
    """
    Devuelve los tags activos filtrados y paginados
    - name: nombre del tag
    - order_by: un string con la forma 'campo:dirección'
        - campo: puede ser cualquier campo válido del modelo (default a name si no existe). Es el campo que se usará como criterio de orden
        - dirección: puede ser asc o desc (default a asc). Es la dirección en la que se ordenaran los campos
    """
    query = db.session.query(Tag).filter_by(is_active=True)

    if name:
        query = query.filter(Tag.name.ilike(f"%{name}%"))

    if order_by:
        field, direction = order_by.split(":")
        column = getattr(Tag, field, Tag.name)
        query = query.order_by(getattr(column, direction, column.asc)())

    return query.paginate(page=page, per_page=int(getenv('PAGINATION_SIZE')))


def find_by_id(tag_id: int):
    """Devuelve un tag por su id (no verifica si está activo o no)"""
    return db.session.query(Tag).filter_by(id=tag_id).first()


def get_tags_name_asc():
    return db.session.query(Tag).order_by(Tag.name).all()


def get_tags_by_ids(tags_ids: Sequence[int]) -> list[Tag]:
    return db.session.query(Tag).filter(Tag.id.in_(tags_ids)).all()
