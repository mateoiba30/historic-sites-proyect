from typing import List, Optional
from geoalchemy2 import WKTElement
from datetime import datetime
from os import getenv
from src.core.models.sites import ConservationStatus
from src.core.models.sites import Site
from src.core.services.tags_service import get_tags_by_ids
from src.core.utils.db import db
from src.core.models.tags import Tag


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


def get_sites_filtered(
    city: Optional[str] = None,
    province: Optional[str] = None,
    tags: Optional[List[str]] = None,
    state: Optional[str] = None,
    registration_date_from: Optional[str] = None,
    registration_date_to: Optional[str] = None,
    name_or_description: Optional[str] = None,
    order_by: Optional[str] = None,
    order_type: Optional[str] = None,
    visibility: Optional[str] = None,
    page: int = 1,
):
    """
    Obtener un listado dado los parámetros dados
    """
    query = db.session.query(Site)

    # Filtro por ciudad (comentado hasta migración de BD)
    if city and city.strip():
        # query = query.filter(Site.city.ilike(f"%{city}%"))
        pass

    # Filtro por provincia (comentado hasta migración de BD)
    if province and province.strip() and province != "":
        # query = query.filter(Site.province == province)
        pass

    # Filtro por tags (SelectMultipleField devuelve lista de strings)
    if tags and len(tags) > 0:
        # Filtrar tags vacíos y convertir a enteros
        tag_ids = []
        for tag in tags:
            if tag and tag.strip():
                try:
                    tag_ids.append(int(tag))
                except ValueError:
                    continue

        if tag_ids:
            # Filtrar sitios que tengan cualquiera de los tags seleccionados
            query = query.join(Site.tags).filter(Tag.id.in_(tag_ids))

    # Filtro por estado de conservación
    if state and state.strip():
        try:
            conservation_status = ConservationStatus(state)
            query = query.filter(Site.conservation_status == conservation_status)
        except ValueError:
            pass

    # Filtro por rango de fechas de registro
    if registration_date_from and registration_date_from.strip():
        try:
            start_date = datetime.strptime(registration_date_from, '%Y-%m-%d')
            # Convertir a datetime al inicio del día
            start_datetime = datetime.combine(start_date.date(), datetime.min.time())
            query = query.filter(Site.created_at >= start_datetime)
        except ValueError:
            pass

    if registration_date_to and registration_date_to.strip():
        try:
            end_date = datetime.strptime(registration_date_to, '%Y-%m-%d')
            # Convertir a datetime al final del día
            end_datetime = datetime.combine(end_date.date(), datetime.max.time())
            query = query.filter(Site.created_at <= end_datetime)
        except ValueError:
            pass

    # Filtro por nombre o descripción
    if name_or_description and name_or_description.strip():
        search_term = f"%{name_or_description}%"
        query = query.filter(
            db.or_(
                Site.name.ilike(search_term),
                Site.short_description.ilike(search_term),
                Site.full_description.ilike(search_term)
            )
        )

    # Filtro por visibilidad
    if visibility and visibility.strip():
        if visibility.lower() == "true":
            query = query.filter(Site.is_visible == True)
        elif visibility.lower() == "false":
            query = query.filter(Site.is_visible == False)

    # Ordenamiento
    if order_by and order_by.strip():
        if order_by == "name":
            if order_type == "desc":
                query = query.order_by(Site.name.desc())
            else:
                query = query.order_by(Site.name.asc())
        elif order_by == "inauguration_date":
            if order_type == "desc":
                query = query.order_by(Site.inauguration_date.desc())
            else:
                query = query.order_by(Site.inauguration_date.asc())
        elif order_by == "city":
            # Comentado hasta migración de BD
            # if order_type == "desc":
            #     query = query.order_by(Site.city.desc())
            # else:
            #     query = query.order_by(Site.city.asc())
            pass
        else:
            # Ordenamiento por defecto si el campo no es reconocido
            query = query.order_by(Site.name.asc())
    else:
        # Ordenamiento por defecto
        query = query.order_by(Site.name.asc())

    # Paginación
    per_page = int(getenv('PAGINATION_SIZE', 24))
    return query.paginate(page=page, per_page=per_page, error_out=False)


def get_site_by_id(site_id: int) -> Optional[Site]:
    """Obtener un sitio por su ID"""
    return db.session.query(Site).filter_by(id=site_id).first()


def update_site(
    site: Site,
    name: str,
    short_description: str,
    full_description: str,
    conservation_status: ConservationStatus,
    inauguration_date: int,
    category_id: int,
    is_visible: bool,
    tags_ids: List[int],
    lat: float,
    lng: float,
):
    """Actualizar un sitio existente"""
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


def get_all_sites_filtered(
    city: Optional[str] = None,
    province: Optional[str] = None,
    tags: Optional[List[str]] = None,
    state: Optional[str] = None,
    registration_date_from: Optional[str] = None,
    registration_date_to: Optional[str] = None,
    name_or_description: Optional[str] = None,
    order_by: Optional[str] = None,
    order_type: Optional[str] = None,
    visibility: Optional[str] = None,
):
    """
    Obtener todos los sitios filtrados sin paginación (para exportar a CSV)
    """
    query = db.session.query(Site)

    # Filtro por ciudad (comentado hasta migración de BD)
    if city and city.strip():
        # query = query.filter(Site.city.ilike(f"%{city}%"))
        pass

    # Filtro por provincia (comentado hasta migración de BD)
    if province and province.strip() and province != "":
        # query = query.filter(Site.province == province)
        pass

    # Filtro por tags (SelectMultipleField devuelve lista de strings)
    if tags and len(tags) > 0:
        # Filtrar tags vacíos y convertir a enteros
        tag_ids = []
        for tag in tags:
            if tag and tag.strip():
                try:
                    tag_ids.append(int(tag))
                except ValueError:
                    continue

        if tag_ids:
            # Filtrar sitios que tengan cualquiera de los tags seleccionados
            query = query.join(Site.tags).filter(Tag.id.in_(tag_ids))

    # Filtro por estado de conservación
    if state and state.strip():
        try:
            conservation_status = ConservationStatus(state)
            query = query.filter(Site.conservation_status == conservation_status)
        except ValueError:
            pass

    # Filtro por rango de fechas de registro
    if registration_date_from and registration_date_from.strip():
        try:
            start_date = datetime.strptime(registration_date_from, '%Y-%m-%d')
            # Convertir a datetime al inicio del día
            start_datetime = datetime.combine(start_date.date(), datetime.min.time())
            query = query.filter(Site.created_at >= start_datetime)
        except ValueError:
            pass

    if registration_date_to and registration_date_to.strip():
        try:
            end_date = datetime.strptime(registration_date_to, '%Y-%m-%d')
            # Convertir a datetime al final del día
            end_datetime = datetime.combine(end_date.date(), datetime.max.time())
            query = query.filter(Site.created_at <= end_datetime)
        except ValueError:
            pass

    # Filtro por nombre o descripción
    if name_or_description and name_or_description.strip():
        search_term = f"%{name_or_description}%"
        query = query.filter(
            db.or_(
                Site.name.ilike(search_term),
                Site.short_description.ilike(search_term),
                Site.full_description.ilike(search_term)
            )
        )

    # Filtro por visibilidad
    if visibility and visibility.strip():
        if visibility.lower() == "true":
            query = query.filter(Site.is_visible == True)
        elif visibility.lower() == "false":
            query = query.filter(Site.is_visible == False)

    # Ordenamiento
    if order_by and order_by.strip():
        if order_by == "name":
            if order_type == "desc":
                query = query.order_by(Site.name.desc())
            else:
                query = query.order_by(Site.name.asc())
        elif order_by == "inauguration_date":
            if order_type == "desc":
                query = query.order_by(Site.inauguration_date.desc())
            else:
                query = query.order_by(Site.inauguration_date.asc())
        elif order_by == "city":
            # Comentado hasta migración de BD
            # if order_type == "desc":
            #     query = query.order_by(Site.city.desc())
            # else:
            #     query = query.order_by(Site.city.asc())
            pass
        else:
            # Ordenamiento por defecto si el campo no es reconocido
            query = query.order_by(Site.name.asc())
    else:
        # Ordenamiento por defecto
        query = query.order_by(Site.name.asc())

    return query.all()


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
