from typing import Optional, List

from src.core.models.sites import Site
from src.core.models.site_images import SiteImage
from src.core.services.sites.sites_service import get_site_by_id, logger
from src.core.utils.db import db
from src.core.utils.upload import upload_image, delete_image


def store_image_v2(site: Site, image):
    """Guardar la imagen para un sitio histórico"""

    # Si tenemos más de 10 imágenes, no se puede agregar.
    if len(site.images) >= 10:
        return False

    image_url = upload_image(image["image_file"], site_id=site.id)

    new_image = SiteImage(
        site_id=site.id,
        image_url=image_url,
        title=image["title"],
        description=image["desc"],
        is_cover=image["is_cover"],
        order=image["order"],
    )
    db.session.add(new_image)

    return True


def store_image_api(site: Site, image):
    """Guardar la imagen para un sitio histórico (API)"""

    # Si tenemos más de 10 imágenes, no se puede agregar.
    if len(site.images) >= 10:
        return False

    new_image = SiteImage(
        site_id=site.id,
        image_url=image["image_url"],
        title=image["title"],
        description=image["description"],
        is_cover=image["is_cover"],
        order=image["order"],
    )
    db.session.add(new_image)

    return True


# TODO: borrar?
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
