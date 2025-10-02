from typing import List
from typing import Optional

from geoalchemy2 import WKTElement

from src.core.models.sites import ConservationStatus
from src.core.models.sites import Site
from src.core.services.tags_service import get_tags_by_ids
from src.core.utils.db import db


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
    lng: str,
):
    site = Site(
        name=name,
        short_description=short_description,
        full_description=full_description,
        conservation_status=conservation_status,
        inauguration_date=inauguration_date,
        category_id=category_id,
        is_visible=is_visible,
        location=WKTElement(f"POINT({lng} {lat})", srid=4326),
        tags=get_tags_by_ids(tags_ids)
    )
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
    lng: str,
):
    """Actualizar un sitio existente"""
    site = get_site_by_id(site_id)

    if not site:
        return None

    # Actualizar los campos del sitio
    site.name = name
    site.short_description = short_description
    site.full_description = full_description
    site.conservation_status = conservation_status
    site.inauguration_date = inauguration_date
    site.category_id = category_id
    site.is_visible = is_visible

    # Si hay un nuevo punto en el edit, se actualiza
    if lat and lng:
        site.location = WKTElement(f"POINT({lng} {lat})", srid=4326)

    # Actualizar los tags
    tags = get_tags_by_ids(tags_ids)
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
