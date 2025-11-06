from flask import Blueprint, render_template, request, g, redirect, url_for, flash

from src.core.services.reviews_service import get_reviews_filtered, get_review_by_id, approve_review, reject_review, delete_review
from src.web.decorators.auth_decorators import can
from src.web.forms.reviews.index import FilterReviewsForm

reviews_bp = Blueprint('reviews', __name__, url_prefix='/reviews')

TEMPLATE_FOLDER = '/pages/reviews/'


@reviews_bp.get('/')
@can('reviews_index')
def index():
    """Mostrar vista con un listado de reseñas"""
    
    # Crear el formulario con los argumentos de la request
    form = FilterReviewsForm(request.args)

    reviews_pagination = get_reviews_filtered(
        status=form.status.data,
        site_id=form.site_id.data,
        rating=form.rating.data,
        created_at_from=form.created_at_from.data,
        created_at_to=form.created_at_to.data,
        user_email=form.user_email.data,
        order_by=form.order_by.data,
        order_type=form.order_type.data,
        page=int(request.args.get("page", "1")),
    )

    args = request.args.to_dict()
    args.pop("page", None)
    
    return render_template(
        TEMPLATE_FOLDER + 'index.html.jinja',
        reviews=reviews_pagination.items if reviews_pagination else [],
        pagination=reviews_pagination,
        form=form,
        args=args
    )


@reviews_bp.get('/<int:review_id>')
@can('reviews_show')
def show(review_id):
    """Mostrar detalles de una reseña específica"""
    review = get_review_by_id(review_id)
    
    if not review:
        from flask import abort
        abort(404)
    
    return render_template(
        TEMPLATE_FOLDER + 'show.html.jinja',
        review=review
    )


@reviews_bp.post('/<int:review_id>/approve')
@can('reviews_approve')
def approve(review_id):
    """Aprobar una reseña"""
    success = approve_review(review_id)
    
    if success:
        flash('Reseña aprobada exitosamente', 'success')
    else:
        flash('Error al aprobar la reseña', 'error')
    
    return redirect(url_for('reviews.show', review_id=review_id))


@reviews_bp.post('/<int:review_id>/reject')
@can('reviews_reject')
def reject(review_id):
    """Rechazar una reseña"""
    rejection_reason = request.form.get('rejection_reason', '').strip()
    
    if not rejection_reason:
        flash('Debe proporcionar un motivo de rechazo', 'error')
        return redirect(url_for('reviews.show', review_id=review_id))
    
    if len(rejection_reason) > 200:
        flash('El motivo de rechazo no puede exceder 200 caracteres', 'error')
        return redirect(url_for('reviews.show', review_id=review_id))
    
    success = reject_review(review_id, rejection_reason)
    
    if success:
        flash('Reseña rechazada exitosamente', 'success')
    else:
        flash('Error al rechazar la reseña', 'error')
    
    return redirect(url_for('reviews.show', review_id=review_id))


@reviews_bp.post('/<int:review_id>/delete')
@can('reviews_destroy')
def destroy(review_id):
    """Eliminar una reseña"""
    success = delete_review(review_id)
    
    if success:
        flash('Reseña eliminada exitosamente', 'success')
        return redirect(url_for('reviews.index'))
    else:
        flash('Error al eliminar la reseña', 'error')
        return redirect(url_for('reviews.show', review_id=review_id))

