from datetime import datetime
from typing import List, Optional
from flask import current_app
from geoalchemy2 import WKTElement
from sqlalchemy import func
from sqlalchemy.orm import joinedload

from src.core.utils.logging_config import get_logger
from src.core.models.sites import ConservationStatus
from src.core.models.sites import Site
from src.core.services.tags_service import get_tags_by_ids
from src.core.utils.db import db
from src.core.models.tags import Tag
from src.core.services.site_events_services import create_site_event, SiteEventTypes
from src.core.models.users_favourite_sites import UserFavouriteSite
from src.core.models.reviews import Review, ReviewStatus
from src.core.models.site_views import SiteView

logger = get_logger(__name__)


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
    province_id: int,
    city: str,
    images,
    user_id: int,
    api_call: bool = False,
):
    # Evitar importaciones circulares:
    from src.core.services.sites.site_images_service import (
        store_image_v2,
        store_image_api,
    )

    try:
        logger.info(f"Creando nuevo sitio: {name}")
        site = Site(
            name=name,
            short_description=short_description,
            full_description=full_description,
            conservation_status=conservation_status,
            inauguration_date=inauguration_date,
            category_id=category_id,
            is_visible=is_visible,
            province_id=province_id,
            city=city,
            location=WKTElement(f"POINT({lng} {lat})", srid=4326),
            tags=get_tags_by_ids(tags_ids),
        )
        db.session.add(site)
        db.session.flush()  # asigna site.id sin hacer el commit

        if not api_call:
            if images:
                for image_form in images:
                    store_image_v2(site, image_form.data)
        else:
            for image in images:
                store_image_api(site, image)

        db.session.commit()

        create_site_event(site.id, user_id, [SiteEventTypes.CREATE])
        logger.info(f"Sitio creado exitosamente - ID: {site.id}, Nombre: {name}")
        return site
    except Exception as e:
        logger.error(f"Error al crear sitio {name}: {str(e)}")
        db.session.rollback()
        return None


def _build_sites_query(
    city: Optional[str] = None,
    province: Optional[int] = None,
    tags: Optional[List[int]] = None,
    state: Optional[str] = None,
    registration_date_from: Optional[str] = None,
    registration_date_to: Optional[str] = None,
    name_or_description: Optional[str] = None,
    order_by: Optional[str] = None,
    order_type: Optional[str] = None,
    visibility: Optional[str] = None,
    lat: Optional[float] = None,
    lon: Optional[float] = None,
    radius: Optional[float] = None,
    is_sysadmin: bool = False,
    only_visible_sites: Optional[bool] = None,
    favorite: Optional[bool] = None,
    user_id: Optional[int] = None,
):
    """
    Función base para construir la query de sitios con todos los filtros aplicados
    """
    query = db.session.query(Site).options(
        joinedload(Site.reviews), joinedload(Site.images)
    )

    if only_visible_sites:
        query = query.filter(Site.is_visible == True)

    if not is_sysadmin:
        query = query.filter(Site.is_active == True)  # Solo activos

    # Filtro por ciudad (comentado hasta migración de BD)
    if city and city.strip():
        query = query.filter(Site.city.ilike(f"%{city}%"))

    # Filtro por provincia (comentado hasta migración de BD)
    if province and province != 0:
        query = query.filter(Site.province_id == province)

    # Filtro por tags (SelectMultipleField devuelve lista de strings)
    if tags and len(tags) > 0:
        query = query.join(Site.tags).filter(Tag.id.in_(tags))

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
            start_date = datetime.strptime(registration_date_from, "%Y-%m-%d")
            # Convertir a datetime al inicio del día
            start_datetime = datetime.combine(start_date.date(), datetime.min.time())
            query = query.filter(Site.created_at >= start_datetime)
        except ValueError:
            pass

    if registration_date_to and registration_date_to.strip():
        try:
            end_date = datetime.strptime(registration_date_to, "%Y-%m-%d")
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
                Site.full_description.ilike(search_term),
            )
        )

        # Filtro por visibilidad

    if visibility == "true":
        query = query.filter(Site.is_visible == True)
    elif visibility == "false":
        query = query.filter(Site.is_visible == False)

    # Filtro por radio (distancia desde un punto)
    if lat is not None and lon is not None and radius is not None:
        # Crear el punto de referencia desde las coordenadas
        # Convertimos el radio de kilómetros a metros
        radius_in_meters = radius * 1000

        # Crear el punto de referencia usando PostGIS con SRID 4326
        reference_point = func.ST_SetSRID(func.ST_MakePoint(lon, lat), 4326)

        # Usar ST_DWithin con use_spheroid para filtrar por distancia en metros
        # ST_DWithin con use_spheroid=True calcula distancias precisas en SRID 4326
        # La distancia debe estar en metros
        query = query.filter(
            func.ST_DWithin(
                Site.location,
                reference_point,
                radius_in_meters,
                True,  # use_spheroid=True para cálculo preciso en coordenadas geográficas
            )
        )

    # Filtro por favoritos del usuario
    # Solo filtrar si está autenticado y favorite=True
    if favorite and user_id is not None:
        query = query.join(UserFavouriteSite).filter(
            UserFavouriteSite.user_id == user_id
        )

    # Ordenamiento
    if order_by and order_by.strip():
        if order_by == "most_viewed":
            # Crear subquery para contar las vistas por sitio
            views_count_subquery = (
                db.session.query(
                    SiteView.site_id,
                    func.count(SiteView.fingerprint).label("view_count"),
                )
                .group_by(SiteView.site_id)
                .subquery()
            )

            # Hacer LEFT JOIN con el subquery
            query = query.outerjoin(
                views_count_subquery, Site.id == views_count_subquery.c.site_id
            )

            # Ordenar por cantidad de vistas descendente (más visto primero), NULLs al final
            query = query.order_by(
                views_count_subquery.c.view_count.desc().nulls_last()
            )
        elif order_by == "rating-5-1" or order_by == "rating-1-5":
            # Crear subquery para calcular el promedio de rating por sitio
            avg_rating_subquery = (
                db.session.query(
                    Review.site_id, func.avg(Review.rating).label("avg_rating")
                )
                .filter(Review.status == ReviewStatus.APPROVED)
                .group_by(Review.site_id)
                .subquery()
            )

            # Hacer LEFT JOIN con el subquery
            query = query.outerjoin(
                avg_rating_subquery, Site.id == avg_rating_subquery.c.site_id
            )

            # Ordenar por el promedio (NULL al final para desc, al principio para asc)
            if order_by == "rating-5-1":
                query = query.order_by(
                    avg_rating_subquery.c.avg_rating.desc().nulls_last()
                )
            else:  # rating-1-5
                query = query.order_by(
                    avg_rating_subquery.c.avg_rating.asc().nulls_last()
                )
        elif order_by == "latest":
            query = query.order_by(Site.created_at.desc())
        elif order_by == "oldest":
            query = query.order_by(Site.created_at.asc())
        elif order_by == "name_asc":
            query = query.order_by(Site.name.asc())
        elif order_by == "name_desc":
            query = query.order_by(Site.name.desc())
        elif order_by == "name":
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
            if order_type == "desc":
                query = query.order_by(Site.city.desc())
            else:
                query = query.order_by(Site.city.asc())

        else:
            # Ordenamiento por defecto si el campo no es reconocido
            query = query.order_by(Site.name.asc())
    else:
        # Ordenamiento por defecto
        query = query.order_by(Site.name.asc())

    return query


def get_sites_filtered(
    city: Optional[str] = None,
    province: Optional[int] = None,
    tags: Optional[List[int]] = None,
    state: Optional[str] = None,
    registration_date_from: Optional[str] = None,
    registration_date_to: Optional[str] = None,
    name_or_description: Optional[str] = None,
    order_by: Optional[str] = None,
    order_type: Optional[str] = None,
    visibility: Optional[str] = None,
    lat: Optional[float] = None,
    lon: Optional[float] = None,
    radius: Optional[float] = None,
    page: int = 1,
    is_sysadmin: bool = False,
    per_page: Optional[int] = None,
    only_visible_sites: Optional[bool] = None,
    favorite: Optional[bool] = None,
    user_id: Optional[int] = None,
):
    """
    Obtener un listado paginado dado los parámetros dados
    """
    query = _build_sites_query(
        city=city,
        province=province,
        tags=tags,
        state=state,
        registration_date_from=registration_date_from,
        registration_date_to=registration_date_to,
        name_or_description=name_or_description,
        order_by=order_by,
        order_type=order_type,
        visibility=visibility,
        lat=lat,
        lon=lon,
        radius=radius,
        is_sysadmin=is_sysadmin,
        only_visible_sites=only_visible_sites,
        favorite=favorite,
        user_id=user_id,
    )

    # Paginación
    per_page = per_page if per_page else current_app.config.get("PAGINATION_SIZE", 24)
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
    province_id: int,
    city: str,
    user_id: int,
):
    """Actualizar un sitio existente"""

    events = get_site_changes(
        site=site,
        name=name,
        short_description=short_description,
        full_description=full_description,
        conservation_status=conservation_status,
        inauguration_date=inauguration_date,
        category_id=category_id,
        is_visible=is_visible,
        tags_ids=tags_ids,
        lat=lat,
        lng=lng,
        province_id=province_id,
        city=city,
    )

    try:
        logger.info(f"Actualizando sitio ID: {site.id}")

        # Actualizar los campos del sitio
        site.name = name
        site.short_description = short_description
        site.full_description = full_description
        site.conservation_status = conservation_status
        site.inauguration_date = inauguration_date
        site.category_id = category_id
        site.is_visible = is_visible
        site.province_id = province_id
        site.city = city
        site.location = WKTElement(f"POINT({lng} {lat})", srid=4326)

        # Actualizar los tags
        tags = get_tags_by_ids(tags_ids)
        site.tags = tags

        db.session.commit()

        if len(events) > 0:
            create_site_event(site_id=site.id, user_id=user_id, events=events)
            logger.info(f"Sitio actualizado con {len(events)} cambios - ID: {site.id}")
        else:
            logger.info(f"Sitio actualizado sin cambios - ID: {site.id}")

        return site
    except Exception as e:
        logger.error(f"Error al actualizar sitio ID {site.id}: {str(e)}")
        db.session.rollback()
        return None


def get_site_changes(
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
    province_id: int,
    city: str,
):
    events: List[SiteEventTypes] = []

    if site.name != name:
        events.append(SiteEventTypes.CHANGE_NAME)
    if site.short_description != short_description:
        events.append(SiteEventTypes.CHANGE_SHORT_DESCRIPTION)
    if site.full_description != full_description:
        events.append(SiteEventTypes.CHANGE_FULL_DESCRIPTION)
    if site.conservation_status != conservation_status:
        events.append(SiteEventTypes.CHANGE_CONSERVATION_STATUS)
    if site.inauguration_date != inauguration_date:
        events.append(SiteEventTypes.CHANGE_INAUGURATION_DATE)
    if site.category_id != category_id:
        events.append(SiteEventTypes.CHANGE_CATEGORY)
    if site.city != city:
        events.append(SiteEventTypes.CHANGE_CITY)
    if site.province_id != province_id:
        events.append(SiteEventTypes.CHANGE_PROVINCE)
    if site.is_visible != is_visible:
        events.append(SiteEventTypes.CHANGE_VISIBLE)

    # Comparación de tags (conjuntos de IDs)
    current_tag_ids = sorted([tag.id for tag in site.tags]) if site.tags else []
    incoming_tag_ids = sorted(tags_ids) if tags_ids else []
    if current_tag_ids != incoming_tag_ids:
        events.append(SiteEventTypes.CHANGE_TAGS)

    # Cambio de coordenadas
    if lng != site.lng and lat != site.lat:
        events.append(SiteEventTypes.CHANGE_COORDINATES)

    print(len(events))

    return events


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
    query = _build_sites_query(
        city=city,
        province=province,
        tags=tags,
        state=state,
        registration_date_from=registration_date_from,
        registration_date_to=registration_date_to,
        name_or_description=name_or_description,
        order_by=order_by,
        order_type=order_type,
        visibility=visibility,
    )

    return query.all()


def delete_site(site_id: int, user_id: int) -> bool:
    """
    Eliminar un sitio y sus relaciones en la tabla pivote

    Args:
        site_id: ID del sitio a eliminar

    Returns:
        True si se eliminó correctamente, False si no existe
    """
    try:
        site = get_site_by_id(site_id)

        if not site:
            logger.warning(f"Intento de eliminar sitio inexistente - ID: {site_id}")
            return False

        logger.info(f"Eliminando sitio ID: {site_id} - {site.name}")

        # Eliminar el sitio de manera logica
        site.is_active = False

        db.session.commit()
        create_site_event(site.id, user_id, [SiteEventTypes.DELETE])
        logger.info(f"Sitio eliminado exitosamente - ID: {site_id}")
        return True
    except Exception as e:
        logger.error(f"Error al eliminar sitio ID {site_id}: {str(e)}")
        db.session.rollback()
        return False


def restore_site(site_id: int, user_id: int) -> bool:
    """
    Restaurar un sitio eliminado (lógicamente)

    Args:
        site_id: ID del sitio a restaurar

    Returns:
        True si se restauró correctamente, False si no existe
    """
    try:
        site = get_site_by_id(site_id)

        if not site:
            logger.warning(f"Intento de restaurar sitio inexistente - ID: {site_id}")
            return False

        logger.info(f"Restaurando sitio ID: {site_id} - {site.name}")

        # Restaurar el sitio
        site.is_active = True

        db.session.commit()
        create_site_event(site.id, user_id, [SiteEventTypes.RESTORE])
        logger.info(f"Sitio restaurado exitosamente - ID: {site_id}")
        return True
    except Exception as e:
        logger.error(f"Error al restaurar sitio ID {site_id}: {str(e)}")
        db.session.rollback()
        return False


def get_active_sites():
    """Obtener todos los sitios activos para usar en formularios"""
    try:
        sites = (
            db.session.query(Site)
            .filter(Site.is_active == True, Site.is_visible == True)
            .order_by(Site.name.asc())
            .all()
        )

        logger.info(f"Obtenidos {len(sites)} sitios activos")
        return sites
    except Exception as e:
        logger.error(f"Error al obtener sitios activos: {str(e)}")
        return []


def add_site_to_favourites(site_id: int, user_id: int) -> bool:
    """
    Agregar un sitio a los favoritos de un usuario
    """
    try:
        # Verificar si el sitio ya está en los favoritos del usuario
        if (
            db.session.query(UserFavouriteSite)
            .filter_by(user_id=user_id, site_id=site_id)
            .first()
        ):
            logger.warning(
                f"El sitio {site_id} ya está en los favoritos del usuario {user_id}"
            )
            return True

        user_favourite_site = UserFavouriteSite(user_id=user_id, site_id=site_id)
        db.session.add(user_favourite_site)
        db.session.commit()
        return True
    except Exception as e:
        logger.error(f"Error al agregar sitio a favoritos: {str(e)}")
        return False


def remove_site_from_favourites(site_id: int, user_id: int) -> bool:
    """
    Remueve un sitio de los favoritos de un usuario
    """
    try:
        user_favourite_site = (
            db.session.query(UserFavouriteSite)
            .filter_by(user_id=user_id, site_id=site_id)
            .first()
        )
        if not user_favourite_site:
            logger.warning(
                f"El sitio {site_id} no está en los favoritos del usuario {user_id}"
            )
            return True

        db.session.delete(user_favourite_site)
        db.session.commit()
        return True
    except Exception as e:
        logger.error(f"Error al agregar sitio a favoritos: {str(e)}")
        return False


def get_user_favourite_sites(
    user_id: int,
    page: int = 1,
    per_page: int = 24,
    order_by: Optional[str] = None,
    order_type: Optional[str] = None,
) -> List[Site]:
    """
    Obtener los sitios favoritos de un usuario
    """
    query = db.session.query(Site).filter(
        Site.favourite_users.any(UserFavouriteSite.user_id == user_id)
    )
    return query.paginate(page=page, per_page=per_page, error_out=False)


def is_user_favourite_site(user_id: int, site_id: int) -> bool:
    """
    Verifica si un sitio es favorito de un usuario
    """
    try:
        favourite = (
            db.session.query(UserFavouriteSite)
            .filter_by(user_id=user_id, site_id=site_id)
            .first()
        )
        return favourite is not None
    except Exception as e:
        logger.error(f"Error al verificar sitio favorito: {str(e)}")
        return False
