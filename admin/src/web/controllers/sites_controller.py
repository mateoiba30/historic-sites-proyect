from flask import Blueprint, render_template, request

from src.web.forms.sites.create import CreateSiteForm

sites_bp = Blueprint('sites', __name__, url_prefix='/sites')

TEMPLATE_FOLDER = '/pages/sites/'


@sites_bp.get('/')
def index():
    """Mostrar vista con un listado de sitios históricos"""
    return render_template(TEMPLATE_FOLDER + 'index.html.jinja')


@sites_bp.get('/create')
def create():
    """Mostrar vista para crear un sitio histórico"""
    return render_template(TEMPLATE_FOLDER + 'create.html.jinja', form=CreateSiteForm())


@sites_bp.get('/edit/<int:site_id>')
def edit(site_id: int):
    """Mostrar vista para editar un sitio histórico"""
    return render_template(TEMPLATE_FOLDER + 'edit.html.jinja')


@sites_bp.post('/store')
def store():
    """Crear un sitio histórico"""
    data = request.form.to_dict()
    data["tags_ids"] = request.form.getlist("tags_ids")
    return data


@sites_bp.post('/update/<int:site_id>')
def update(site_id: int):
    """Editar un sitio histórico"""
    return request.form.to_dict()


@sites_bp.post('/destroy/<int:site_id>')
def destroy(site_id: int):
    """Eliminar un tag"""
    return f"Eliminar sitio histórico con id {site_id}"


@sites_bp.get('/csv')
def export_to_csv():
    return f"Exportar a CSV"
