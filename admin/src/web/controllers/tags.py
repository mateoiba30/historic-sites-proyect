from flask import Blueprint, render_template, request
from src.core.services.tags_service import get_tags_filtered
from web.forms.tags.index import FilterTagsForm

tags_bp = Blueprint('tags', __name__, url_prefix='/tags')

TEMPLATE_FOLDER = '/pages/tags/'


@tags_bp.route('/')
def index():
    """Mostrar vista con un listado de tags"""

    tags_pagination = get_tags_filtered(
        name=request.args.get('name'),
        order_by=request.args.get('order_by', 'name:asc'),
        page=int(request.args.get('page', '1')),
    )

    args = request.args.to_dict()
    args.pop("page", None)

    return render_template(
        TEMPLATE_FOLDER + 'index.html.jinja',
        form=FilterTagsForm(request.args),
        pagination=tags_pagination,
        args=args
    )


@tags_bp.route('/create')
def create():
    """Mostrar vista para crear un tag"""
    return render_template(TEMPLATE_FOLDER + 'create.html.jinja')


@tags_bp.route('/edit/<int:tag_id>')
def edit(tag_id):
    """Mostrar vista para editar un tag"""
    return render_template(TEMPLATE_FOLDER + 'edit.html.jinja')


@tags_bp.route('/store', methods=['POST'])
def store():
    """Crear un tag"""
    return "Crear tag"


@tags_bp.route('/update/<int:tag_id>', methods=['POST'])
def update(tag_id):
    """Editar un tag"""
    return f'Actualizar tag con id {tag_id}'


@tags_bp.route('/destroy/<int:tag_id>', methods=['POST'])
def destroy(tag_id):
    """Eliminar un tag"""
    return f"Eliminar tag con id {tag_id}"
