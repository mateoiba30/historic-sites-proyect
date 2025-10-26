from flask import Blueprint, render_template, request, g

from src.core.services.reviews_service import get_reviews_filtered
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

    print("......................................................")
    print("hay un total de", reviews_pagination.total, "reviews")
    
    args = request.args.to_dict()
    args.pop("page", None)
    
    return render_template(
        TEMPLATE_FOLDER + 'index.html.jinja',
        reviews=reviews_pagination.items if reviews_pagination else [],
        pagination=reviews_pagination,
        form=form,
        args=args
    )

