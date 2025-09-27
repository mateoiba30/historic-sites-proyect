from flask import Blueprint, render_template, request, flash, redirect, url_for, abort
from src.core.services.tags_service import get_tags_filtered, create_tag, find_by_id, update_tag
from web.forms.tags.create import CreateTagForm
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
    return render_template(TEMPLATE_FOLDER + 'create.html.jinja', form=CreateTagForm())


@tags_bp.route('/edit/<int:tag_id>')
def edit(tag_id):
    """Mostrar vista para editar un tag"""
    tag = find_by_id(tag_id)

    if not tag:
        return abort(404)

    form = CreateTagForm(name=tag.name)
    return render_template(TEMPLATE_FOLDER + 'edit.html.jinja', form=form, tag=tag)


@tags_bp.route('/store', methods=['POST'])
def store():
    """Crear un tag"""
    form = CreateTagForm()

    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + 'create.html.jinja', form=form)

    create_tag(name=form.name.data)

    flash('Tag creado con éxito', 'success')
    return redirect(url_for('tags.create'))


@tags_bp.route('/update/<int:tag_id>', methods=['POST'])
def update(tag_id):
    """Editar un tag"""
    tag = find_by_id(tag_id)
    if not tag:
        abort(404)

    form = CreateTagForm()
    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + 'edit.html.jinja', form=form, tag=tag)

    update_tag(tag_id, form.name.data)

    flash("Tag actualizado con éxito", "success")
    return redirect(url_for("tags.index"))


@tags_bp.route('/destroy/<int:tag_id>', methods=['POST'])
def destroy(tag_id):
    """Eliminar un tag"""
    return f"Eliminar tag con id {tag_id}"
