from typing import Sequence
from flask import current_app
from slugify import slugify
from sqlalchemy import func, case

from src.core.models.tags import Tag
from src.core.models.users import User
from src.core.models.sites import Site
from src.core.utils.db import db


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
        return (
            False,
            "No se pudo crear el tag porque ya existe un tag con un nombre similar",
        )

    db.session.add(Tag(name=name, slug=generate_slug(name)))
    db.session.commit()
    return True, "Tag creado correctamente"


def update_tag(current_user: User, tag: Tag, name: str):
    if not tag or (not tag.is_active and not current_user.is_sysadmin):
        return False, "El tag no existe o fue eliminado"

    slug = generate_slug(name)
    if slug != tag.slug and slug_exists(slug):
        return False, "Ya existe un tag con nombre similar"

    tag.name = name
    tag.slug = slug
    db.session.commit()
    return True, "Tag actualizado correctamente"


def delete_tag(tag: Tag):
    """
    Marca un tag como inactivo (soft delete).
    La operación falla si el tag tiene sitios asociados.
    """
    if not tag or not tag.is_active:
        return False, "El tag no existe o fue eliminado"

    has_active_sites = db.session.query(
        (
            db.session.query(Site)
            .with_parent(tag, Tag.sites)
            .filter(Site.is_active == True)
            .exists()
        )
    ).scalar()

    if has_active_sites:
        return (
            False,
            "No se pudo eliminar el tag porque existen sitios activos asociados",
        )

    tag.is_active = False
    db.session.commit()
    return True, "Tag eliminado correctamente"


def restore_tag(tag: Tag):
    if not tag:
        return False, "El tag no existe"
    tag.is_active = True
    db.session.commit()
    return True, "Tag restaurado correctamente"


def get_tags_filtered(
    current_user: User, name: str = "", order_by: str = "name:asc", page: int = 1
):
    """
    Devuelve los tags activos filtrados y paginados, incluyendo un conteo de los sitios activos.
    - name: nombre del tag
    - order_by: un string con la forma 'campo:dirección'
        - campo: puede ser cualquier campo válido del modelo o 'active_sites_count' (default a name si no existe). Es el campo que se usará como criterio de orden
        - dirección: puede ser asc o desc (default a asc). Es la dirección en la que se ordenaran los campos
    """
    active_sites_count = func.count(case((Site.is_active, Site.id))).label(
        "active_sites_count"
    )

    query = db.session.query(Tag, active_sites_count).outerjoin(Tag.sites).group_by(Tag)

    if not current_user.is_sysadmin:
        query = query.filter(Tag.is_active == True)

    if name:
        query = query.filter(Tag.name.ilike(f"%{name}%"))

    if order_by:
        field, direction = order_by.split(":")
        column = (
            active_sites_count
            if field == "active_sites_count"
            else getattr(Tag, field, Tag.name)
        )
        direction = "desc" if direction == "desc" else "asc"
        query = query.order_by(getattr(column, direction)())

    return query.paginate(
        page=page, per_page=current_app.config.get("PAGINATION_SIZE", 24)
    )


def find_by_id(tag_id: int):
    """Devuelve un tag por su id (no verifica si está activo o no)"""
    return db.session.query(Tag).filter_by(id=tag_id).first()


def get_active_tags_name_asc():
    return db.session.query(Tag).filter_by(is_active=True).order_by(Tag.name).all()


def get_active_tags_name_asc_paginated(page: int = 1, per_page: int = 10):
    return (
        db.session.query(Tag)
        .filter_by(is_active=True)
        .order_by(Tag.name)
        .paginate(
            page=page,
            per_page=per_page or current_app.config.get("PAGINATION_SIZE", 24),
        )
    )


def get_tags_by_ids(tags_ids: Sequence[int]) -> list[Tag]:
    return db.session.query(Tag).filter(Tag.id.in_(tags_ids)).all()
