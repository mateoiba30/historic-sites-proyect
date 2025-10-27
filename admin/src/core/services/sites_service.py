from typing import List, Optional
from geoalchemy2 import WKTElement
from datetime import datetime
from os import getenv
from src.core.utils.logging_config import get_logger
from src.core.models.sites import ConservationStatus
from src.core.models.sites import Site
from src.core.models.site_images import SiteImage
from src.core.services.tags_service import get_tags_by_ids
from src.core.utils.db import db
from src.core.models.tags import Tag
from src.core.services.site_events_services import create_site_event, SiteEventTypes
from src.core.utils.upload import upload_image, delete_image

logger = get_logger(__name__)


def create_site(
    name: str,
    short_description: str,
    full_description: str,
    conservation_status: ConservationStatus,
    inauguration_date: int,
    category_id: int,
    city: str,
    province_id: int,
    is_visible: bool,
    tags_ids: List[int],
    lat: str,
    lng: str,
    user_id: int,
):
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
    is_sysadmin: bool = False,
):
    """
    Función base para construir la query de sitios con todos los filtros aplicados
    """
    query = db.session.query(Site)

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
    page: int = 1,
    is_sysadmin: bool = False,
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
        is_sysadmin=is_sysadmin,
    )

    # Paginación
    per_page = int(getenv("PAGINATION_SIZE", 24))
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


def store_image(site_id: int, title: str, description: str, image):
    """Guardar imágenes de un sitio histórico"""
    image_url = upload_image(image, site_id=site_id)
    site = get_site_by_id(site_id)
    if not site:
        return False

    count_images = len(site.images)
    # si tenemos mas de 10 imagenes, no se puede agregar
    if count_images >= 10:
        return False

    image = SiteImage(
        site_id=site.id,
        image_url=image_url,
        title=title,
        description=description,
        order=count_images + 1,
    )
    db.session.add(image)
    db.session.commit()
    return True


def destroy_image(image_id: int) -> bool:
    """Eliminar una imagen de un sitio histórico"""
    image = db.session.query(SiteImage).filter_by(id=image_id).first()
    if not image:
        return False
    if image.is_cover:
        return False  # No se puede eliminar la imagen de portada

    delete_image(image.image_url)
    db.session.delete(image)
    db.session.commit()
    return True


def get_site_image_by_id(image_id: int) -> Optional[SiteImage]:
    """Obtener una imagen por su ID"""
    return db.session.query(SiteImage).filter_by(id=image_id).first()


def get_site_images_by_site_id(site_id: int) -> List[SiteImage]:
    """Obtener todas las imágenes de un sitio"""
    return (
        db.session.query(SiteImage)
        .filter_by(site_id=site_id)
        .order_by(SiteImage.order.asc())
        .all()
    )


def update_site_image(
    title: str,
    description: str,
    is_cover: bool,
    order: int,
    image_id: int,
) -> Optional[SiteImage]:
    """Actualizar una imagen de un sitio histórico"""

    logger.info(f"Actualizando imagen ID: {image_id}")

    # Actualizar los campos de la imagen
    image = db.session.query(SiteImage).filter_by(id=image_id).first()
    if not image:
        return None

    # Quiere actualizar la imagen a portada y ya hay una portada, la desmarca
    if is_cover and not image.is_cover:
        current_cover_image = (
            db.session.query(SiteImage)
            .filter_by(site_id=image.site_id)
            .filter_by(is_cover=True)
            .first()
        )

        if current_cover_image:
            current_cover_image.is_cover = False

    # Quiere actualizar la orden y ya hay una imagen en esa orden, la actualiza
    current_image_order = (
        db.session.query(SiteImage)
        .filter_by(site_id=image.site_id)
        .filter_by(order=order)
        .first()
    )
    if current_image_order:
        current_image_order.order = image.order

    image.title = title
    image.description = description
    image.is_cover = is_cover
    image.order = order

    db.session.commit()

    logger.info(f"Imagen actualizada exitosamente - ID: {image.id}")
    return image
