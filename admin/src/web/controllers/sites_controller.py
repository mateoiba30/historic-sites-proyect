from flask import Blueprint, flash, render_template, request, redirect, url_for
from src.core.services.sites_service import (
    create_site,
    get_sites_filtered,
    get_site_by_id,
    update_site,
    delete_site,
)
from src.web.forms.sites.create import CreateSiteForm
from src.web.forms.sites.index import FilterSitesForm

sites_bp = Blueprint("sites", __name__, url_prefix="/sites")

TEMPLATE_FOLDER = "/pages/sites/"


@sites_bp.get("/")
def index():
    """Mostrar vista con un listado de sitios históricos"""
    
    # Crear el formulario con los argumentos de la request
    form = FilterSitesForm(request.args)
    
    # Obtener tags como lista (SelectMultipleField devuelve lista)
    tags_list = request.args.getlist("tags")
    
    # Manejar el checkbox de visibilidad
    visibility_value = None
    if form.visibility.data:  # Si el checkbox está marcado
        visibility_value = "true"
    
    sites_pagination = get_sites_filtered(
        city=request.args.get("city"),
        province=request.args.get("province"),
        tags=tags_list if tags_list else None,
        state=request.args.get("state"),
        registration_date_from=request.args.get("registration_date_from"),
        registration_date_to=request.args.get("registration_date_to"),
        name_or_description=request.args.get("name_or_description"),
        order_by=request.args.get("order_by"),
        order_type=request.args.get("order_type"),
        visibility=visibility_value,
        page=int(request.args.get("page", "1")),
    )

    # Preparar argumentos para mantener filtros en paginación
    args = request.args.to_dict()
    args.pop("page", None)

    return render_template(
        TEMPLATE_FOLDER + "index.html.jinja",
        sites=sites_pagination.items,  # Los items de la paginación
        pagination=sites_pagination,   # El objeto de paginación completo
        form=form,
        args=args
    )


@sites_bp.get("/<int:site_id>")
def show(site_id: int):
    """Mostrar vista del sitio histórico con id"""
    site = get_site_by_id(site_id)
    if not site:
        flash("Sitio no encontrado", "error")
        return render_template(TEMPLATE_FOLDER + "index.html.jinja")
    return render_template(TEMPLATE_FOLDER + "show.html.jinja", site=site)


@sites_bp.get("/create")
def create():
    """Mostrar vista para crear un sitio histórico"""
    return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=CreateSiteForm())


@sites_bp.get("/edit/<int:site_id>")
def edit(site_id: int):
    """Mostrar vista para editar un sitio histórico"""
    site = get_site_by_id(site_id)
    if not site:
        flash("Sitio no encontrado", "error")
        return render_template(TEMPLATE_FOLDER + "index.html.jinja")

    # Pre-cargar el formulario con los datos del sitio
    form = CreateSiteForm(
        name=site.name,
        short_description=site.short_description,
        full_description=site.full_description,
        conservation_status=site.conservation_status.value,
        inauguration_date=site.inauguration_date,
        category_id=site.category_id,
        is_visible=site.is_visible,
        tags_ids=[tag.id for tag in site.tags],
    )

    return render_template(TEMPLATE_FOLDER + "edit.html.jinja", form=form, site=site)


@sites_bp.post("/store")
def store():
    """Crear un sitio histórico"""

    site = create_site(
        name=request.form.get("name"),
        short_description=request.form.get("short_description"),
        full_description=request.form.get("full_description"),
        conservation_status=request.form.get("conservation_status"),
        inauguration_date=int(request.form.get("inauguration_date")),
        category_id=int(request.form.get("category_id")),
        is_visible=bool(request.form.get("is_visible")),
        tags_ids=list(map(int, request.form.getlist("tags_ids"))),
    )
    if site:
        flash("Sitio histórico creado con éxito", "success")
    else:
        flash("Error al crear el sitio histórico", "error")
    data = request.form.to_dict()

    data["tags_ids"] = request.form.getlist("tags_ids")
    flash("Sitio histórico creado con éxito", "success")
    return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=CreateSiteForm())


@sites_bp.post("/update/<int:site_id>")
def update(site_id: int):
    """Editar un sitio histórico"""
    site = update_site(
        site_id=site_id,
        name=request.form.get("name"),
        short_description=request.form.get("short_description"),
        full_description=request.form.get("full_description"),
        conservation_status=request.form.get("conservation_status"),
        inauguration_date=int(request.form.get("inauguration_date")),
        category_id=int(request.form.get("category_id")),
        is_visible=bool(request.form.get("is_visible")),
        tags_ids=list(map(int, request.form.getlist("tags_ids"))),
    )

    if site:
        flash("Sitio histórico actualizado con éxito", "success")
        return redirect(url_for("sites.show", site_id=site_id))
    else:
        flash("Error al actualizar el sitio histórico", "error")
        return redirect(url_for("sites.edit", site_id=site_id))


@sites_bp.post("/destroy/<int:site_id>")
def destroy(site_id: int):
    """Eliminar un sitio histórico"""
    deleted = delete_site(site_id)
    if deleted:
        flash("Sitio histórico eliminado con éxito", "success")
    else:
        flash("Error al eliminar el sitio histórico. No se encontró el sitio.", "error")
    return redirect(url_for("sites.index"))


@sites_bp.get("/csv")
def export_to_csv():
    return f"Exportar a CSV"
