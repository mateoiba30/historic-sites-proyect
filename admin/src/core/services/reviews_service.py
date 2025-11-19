from typing import Optional, Union
from datetime import datetime, date
from flask import current_app
from os import getenv
from src.core.utils.logging_config import get_logger
from src.core.models.reviews import Review, ReviewStatus
from src.core.utils.db import db

logger = get_logger(__name__)


def _build_reviews_query(
    status: Optional[str] = None,
    site_id: Optional[int] = None,
    rating: Optional[int] = None,
    created_at_from: Optional[Union[str, date]] = None,
    created_at_to: Optional[Union[str, date]] = None,
    user_email: Optional[str] = None,
    order_by: Optional[str] = None,
    order_type: Optional[str] = None,
):
    """
    Función base para construir la query de reviews con todos los filtros aplicados
    """
    query = db.session.query(Review)

    # Filtro por estado
    if status and status.strip():
        try:
            review_status = ReviewStatus(status)
            query = query.filter(Review.status == review_status)
        except ValueError:
            pass

    # Filtro por sitio
    if site_id and site_id != 0:
        query = query.filter(Review.site_id == site_id)

    # Filtro por calificación
    if rating and rating != 0:
        query = query.filter(Review.rating == rating)

    # Filtro por rango de fechas de creación
    if created_at_from:
        try:
            # Manejar tanto string como objeto date
            if isinstance(created_at_from, str):
                if created_at_from.strip():
                    start_date = datetime.strptime(created_at_from, "%Y-%m-%d")
                else:
                    start_date = None
            else:
                # Es un objeto date
                start_date = created_at_from

            if start_date:
                # Convertir a datetime al inicio del día
                start_datetime = datetime.combine(start_date, datetime.min.time())
                query = query.filter(Review.created_at >= start_datetime)
        except (ValueError, TypeError):
            pass

    if created_at_to:
        try:
            # Manejar tanto string como objeto date
            if isinstance(created_at_to, str):
                if created_at_to.strip():
                    end_date = datetime.strptime(created_at_to, "%Y-%m-%d")
                else:
                    end_date = None
            else:
                # Es un objeto date
                end_date = created_at_to

            if end_date:
                # Convertir a datetime al final del día
                end_datetime = datetime.combine(end_date, datetime.max.time())
                query = query.filter(Review.created_at <= end_datetime)
        except (ValueError, TypeError):
            pass

    # Filtro por email de usuario
    if user_email and user_email.strip():
        search_term = f"%{user_email}%"
        query = query.filter(Review.user_email.ilike(search_term))

    # Ordenamiento
    if order_by and order_by.strip():
        if order_by == "created_at":
            if order_type == "desc":
                query = query.order_by(Review.created_at.desc())
            else:
                query = query.order_by(Review.created_at.asc())
        elif order_by == "rating":
            if order_type == "desc":
                query = query.order_by(Review.rating.desc())
            else:
                query = query.order_by(Review.rating.asc())
        elif order_by == "status":
            if order_type == "desc":
                query = query.order_by(Review.status.desc())
            else:
                query = query.order_by(Review.status.asc())
        elif order_by == "user_email":
            if order_type == "desc":
                query = query.order_by(Review.user_email.desc())
            else:
                query = query.order_by(Review.user_email.asc())
        else:
            # Ordenamiento por defecto si el campo no es reconocido
            query = query.order_by(Review.created_at.desc())
    else:
        # Ordenamiento por defecto
        query = query.order_by(Review.created_at.desc())

    return query


def get_reviews_filtered(
    status: Optional[str] = None,
    site_id: Optional[int] = None,
    rating: Optional[int] = None,
    created_at_from: Optional[Union[str, date]] = None,
    created_at_to: Optional[Union[str, date]] = None,
    user_email: Optional[str] = None,
    order_by: Optional[str] = None,
    order_type: Optional[str] = None,
    page: int = 1,
    per_page: Optional[int] = None,
):
    """
    Obtener un listado paginado de reviews dado los parámetros dados
    """
    query = _build_reviews_query(
        status=status,
        site_id=site_id,
        rating=rating,
        created_at_from=created_at_from,
        created_at_to=created_at_to,
        user_email=user_email,
        order_by=order_by,
        order_type=order_type,
    )

    # Paginación
    if per_page is None:
        per_page = int(getenv("PAGINATION_SIZE", 24))
    return query.paginate(page=page, per_page=per_page, error_out=False)


def get_review_by_id(review_id: int) -> Optional[Review]:
    """Obtener una review por su ID"""
    return db.session.query(Review).filter_by(id=review_id).first()


def create_review(
    site_id: int,
    user_email: str,
    rating: int,
    content: str,
):
    """Crear una nueva review"""
    try:
        logger.info(f"Creando nueva review para sitio {site_id} por {user_email}")
        review = Review(
            site_id=site_id,
            user_email=user_email,
            rating=rating,
            content=content,
            status=ReviewStatus.PENDING,
        )
        db.session.add(review)
        db.session.commit()
        logger.info(f"Review creada exitosamente - ID: {review.id}")
        return review
    except Exception as e:
        logger.error(f"Error al crear review: {str(e)}")
        db.session.rollback()
        return None


def update_review_status(
    review_id: int,
    status: ReviewStatus,
    rejection_reason: Optional[str] = None,
):
    """Actualizar el estado de una review"""
    try:
        review = get_review_by_id(review_id)
        if not review:
            logger.warning(f"Review no encontrada - ID: {review_id}")
            return False

        logger.info(f"Actualizando estado de review ID: {review_id} a {status.value}")
        review.status = status
        if rejection_reason:
            review.rejection_reason = rejection_reason

        db.session.commit()
        logger.info(f"Review actualizada exitosamente - ID: {review_id}")
        return True
    except Exception as e:
        logger.error(f"Error al actualizar review ID {review_id}: {str(e)}")
        db.session.rollback()
        return False


def approve_review(review_id: int) -> bool:
    """Aprobar una review"""
    try:
        review = get_review_by_id(review_id)
        if not review:
            logger.warning(f"Review no encontrada - ID: {review_id}")
            return False

        logger.info(f"Aprobando review ID: {review_id}")
        review.status = ReviewStatus.APPROVED
        review.rejection_reason = None  # Limpiar motivo de rechazo si existía

        db.session.commit()
        logger.info(f"Review aprobada exitosamente - ID: {review_id}")
        return True
    except Exception as e:
        logger.error(f"Error al aprobar review ID {review_id}: {str(e)}")
        db.session.rollback()
        return False


def reject_review(review_id: int, rejection_reason: str) -> bool:
    """Rechazar una review con motivo"""
    try:
        review = get_review_by_id(review_id)
        if not review:
            logger.warning(f"Review no encontrada - ID: {review_id}")
            return False

        logger.info(f"Rechazando review ID: {review_id}")
        review.status = ReviewStatus.REJECTED
        review.rejection_reason = rejection_reason

        db.session.commit()
        logger.info(f"Review rechazada exitosamente - ID: {review_id}")
        return True
    except Exception as e:
        logger.error(f"Error al rechazar review ID {review_id}: {str(e)}")
        db.session.rollback()
        return False


def delete_review(review_id: int) -> bool:
    """Eliminar una review"""
    try:
        review = get_review_by_id(review_id)
        if not review:
            logger.warning(f"Review no encontrada - ID: {review_id}")
            return False

        logger.info(f"Eliminando review ID: {review_id}")
        db.session.delete(review)
        db.session.commit()
        logger.info(f"Review eliminada exitosamente - ID: {review_id}")
        return True
    except Exception as e:
        logger.error(f"Error al eliminar review ID {review_id}: {str(e)}")
        db.session.rollback()
        return False


def is_review_from_user(review_id: int, user_email: str) -> bool:
    """
    Verifica si una review pertenece a un usuario específico
    """
    try:
        review = (
            db.session.query(Review)
            .filter_by(id=review_id, user_email=user_email)
            .first()
        )
        return review is not None
    except Exception as e:
        logger.error(f"Error al verificar review del usuario: {str(e)}")
        return False
