import logging
from src.core.utils.db import db
from src.core.models.sites import Site
from src.core.models.site_events import SiteEvent, SiteEventTypes
from typing import Optional, Dict, Any
from src.core.models.sites import ConservationStatus
from typing import List
from src.core.models.tags import Tag
from geoalchemy2 import WKTElement


def create_site(
    name: str,
    short_description: str,
    full_description: str,
    conservation_status: ConservationStatus,
    inauguration_date: int,
    category_id: int,
    is_visible: bool,
    tags_ids: List[int],
    lat: str,
    lon: str,
):
    print(
        name,
        short_description,
        full_description,
        conservation_status,
        inauguration_date,
        category_id,
        is_visible,
        tags_ids,
    )

    # Generate the location point
    point = WKTElement(f"POINT({lon} {lat})", srid=4326)

    # Create the site object
    site = Site(
        name=name,
        short_description=short_description,
        full_description=full_description,
        conservation_status=ConservationStatus(conservation_status),
        inauguration_date=inauguration_date,
        category_id=category_id,
        is_visible=is_visible,
        location=point,
    )

    # Add the tags related to the site in the pivot table

    # Add the tags to the site
    tags = db.session.query(Tag).filter(Tag.id.in_(tags_ids)).all()
    site.tags = tags
    db.session.add(site)
    db.session.commit()

    return site


def get_sites_filtered():
    sites = db.session.query(Site).limit(24)
    return sites


def get_site_by_id(site_id: int) -> Optional[Site]:
    """Obtener un sitio por su ID"""
    return db.session.query(Site).filter_by(id=site_id).first()


def update_site(
    site_id: int,
    name: str,
    short_description: str,
    full_description: str,
    conservation_status: ConservationStatus,
    inauguration_date: int,
    category_id: int,
    is_visible: bool,
    tags_ids: List[int],
    lat: str,
    lon: str,
):
    """Actualizar un sitio existente"""
    site = get_site_by_id(site_id)

    if not site:
        return None

    # Actualizar los campos del sitio
    site.name = name
    site.short_description = short_description
    site.full_description = full_description
    site.conservation_status = ConservationStatus(conservation_status)
    site.inauguration_date = inauguration_date
    site.category_id = category_id
    site.is_visible = is_visible
    if lat and lon:
        site.location = WKTElement(f"POINT({lon} {lat})", srid=4326)

    # Actualizar los tags
    tags = db.session.query(Tag).filter(Tag.id.in_(tags_ids)).all()
    site.tags = tags

    db.session.commit()

    return site


def delete_site(site_id: int) -> bool:
    """
    Eliminar un sitio y sus relaciones en la tabla pivote

    Args:
        site_id: ID del sitio a eliminar

    Returns:
        True si se eliminó correctamente, False si no existe
    """
    site = get_site_by_id(site_id)

    if not site:
        return False

    # Limpiar las relaciones con tags en la tabla pivote
    site.tags = []

    # Eliminar el sitio
    db.session.delete(site)
    db.session.commit()

    return True
