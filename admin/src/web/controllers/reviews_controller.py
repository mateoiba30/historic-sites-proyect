from flask import Blueprint, render_template, request, g

# TODO: Importar el servicio de reviews cuando esté disponible
# from src.core.services.reviews_service import get_reviews_filtered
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
    
    # TODO: Implementar la lógica de filtrado cuando el servicio esté disponible
    # reviews_pagination = get_reviews_filtered(
    #     status=form.status.data,
    #     site_id=form.site_id.data,
    #     rating=form.rating.data,
    #     created_at_from=form.created_at_from.data,
    #     created_at_to=form.created_at_to.data,
    #     user_email=form.user_email.data,
    #     order_by=form.order_by.data,
    #     order_type=form.order_type.data,
    #     page=int(request.args.get("page", "1")),
    # )
    
    # Por ahora, retornamos datos de ejemplo
    #reviews_pagination = None  # Placeholder para el objeto de paginación
    
    # Datos de ejemplo para testing
    reviews_example = [
        {
            'id': 1,
            'site_id': 15,
            'user_email': 'juan.perez@example.com',
            'rating': 5,
            'content': 'Excelente sitio histórico, muy bien conservado. La visita guiada fue muy informativa y el lugar está impecable.',
            'status': 'approved',
            'rejection_reason': None
        },
        {
            'id': 2,
            'site_id': 23,
            'user_email': 'maria.gonzalez@example.com',
            'rating': 4,
            'content': 'Muy interesante, recomendable para turistas. Aunque podría mejorar la señalización.',
            'status': 'approved',
            'rejection_reason': None
        },
        {
            'id': 3,
            'site_id': 8,
            'user_email': 'carlos.lopez@example.com',
            'rating': 2,
            'content': 'Horrible experiencia, lugar sucio.',
            'status': 'rejected',
            'rejection_reason': 'Contenido inapropiado y sin fundamento'
        },
        {
            'id': 4,
            'site_id': 42,
            'user_email': 'ana.martinez@example.com',
            'rating': 5,
            'content': 'Increíble lugar, lleno de historia. Los guías son muy amables y conocedores.',
            'status': 'pending',
            'rejection_reason': None
        },
        {
            'id': 5,
            'site_id': 15,
            'user_email': 'pedro.sanchez@example.com',
            'rating': 3,
            'content': 'Está bien, pero esperaba más del lugar según las fotos que vi.',
            'status': 'approved',
            'rejection_reason': None
        },
        {
            'id': 6,
            'site_id': 31,
            'user_email': 'lucia.fernandez@example.com',
            'rating': 4,
            'content': 'Hermoso lugar, ideal para pasar el día. Muy recomendable para familias.',
            'status': 'pending',
            'rejection_reason': None
        },
    ]
    
    args = request.args.to_dict()
    args.pop("page", None)
    
    return render_template(
        TEMPLATE_FOLDER + 'index.html.jinja',
        reviews=reviews_example,  # Datos de ejemplo
        #pagination=reviews_pagination,
        form=form,
        args=args
    )

