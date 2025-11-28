from src.core.models.site_views import SiteView
from src.core.utils.db import db
from src.core.utils.logging_config import get_logger

logger = get_logger(__name__)


def mark_viewed_site(site_id: int, fingerprint: str):
    """
    Marcar un sitio como visto en base a un fingerprint.

    Args:
        site_id: ID del sitio a marcar como visto
        fingerprint: Hash del fingerprint del visitante

    Returns:
        SiteView si se creó o encontró el registro existente, None en caso de error

    """
    try:
        # Buscar si ya existe un registro con el fingerprint y site_id
        existing_view = (
            db.session.query(SiteView)
            .filter_by(fingerprint=fingerprint, site_id=site_id)
            .first()
        )

        # Si ya existe, retornar sin hacer nada
        if existing_view:
            logger.info(
                f"Vista ya registrada - Fingerprint: {fingerprint[:10]}..., Sitio ID: {site_id}"
            )
            return existing_view

        # Si no existe, crear un nuevo registro
        logger.info(
            f"Registrando nueva vista - Fingerprint: {fingerprint[:10]}..., Sitio ID: {site_id}"
        )
        new_view = SiteView(fingerprint=fingerprint, site_id=site_id)
        db.session.add(new_view)
        db.session.commit()
        logger.info(
            f"Vista registrada exitosamente - Fingerprint: {fingerprint[:10]}..., Sitio ID: {site_id}"
        )
        return new_view
    except Exception as e:
        logger.exception(
            f"Error al marcar sitio como visto - Fingerprint: {fingerprint[:10]}..., Sitio ID: {site_id}: {e!s}"
        )
        db.session.rollback()
        return None
