from flask import Blueprint, flash, render_template, request, redirect, url_for, abort
from src.core.services.sites_service import (
    create_site,
    get_sites_filtered,
    get_site_by_id,
    update_site,
    delete_site,
)
from src.web.forms.sites.create import CreateSiteForm
from src.web.forms.sites.index import FilterSitesForm
from src.web.decorators.auth_decorators import protected_route, can

sites_bp = Blueprint("sites", __name__, url_prefix="/sites")

TEMPLATE_FOLDER = "/pages/sites/"


@sites_bp.get("/")
@protected_route
@can('sites_index')
def index():
    """Mostrar vista con un listado de sitios históricos"""

    # Crear el formulario con los argumentos de la request
    form = FilterSitesForm(request.args)

    # Manejar el checkbox de visibilidad
    # visibility_value = None
    # if form.visibility.data:  # Si el checkbox está marcado
    #     visibility_value = "true"

    sites_pagination = get_sites_filtered(
        city=form.data.get("city"),
        province=form.data.get("province"),
        tags=form.data.get("tags"),
        state=form.data.get("state"),
        registration_date_from=form.data.get("registration_date_from"),
        registration_date_to=form.data.get("registration_date_to"),
        name_or_description=form.data.get("name_or_description"),
        order_by=form.data.get("order_by"),
        order_type=form.data.get("order_type"),
        visibility=form.data.get("visibility"),
        page=int(request.args.get("page", "1")),
    )

    # Preparar argumentos para mantener filtros en paginación
    args = request.args.to_dict()
    args.pop("page", None)

    return render_template(
        TEMPLATE_FOLDER + "index.html.jinja",
        sites=sites_pagination.items,  # Los items de la paginación
        pagination=sites_pagination,  # El objeto de paginación completo
        form=form,
        args=args,
    )


@sites_bp.get("/<int:site_id>")
@protected_route
@can('sites_show')
def show(site_id: int):
    """Mostrar vista del sitio histórico con id"""
    site = get_site_by_id(site_id)
    if not site:
        abort(404)

    return render_template(TEMPLATE_FOLDER + "show.html.jinja", site=site)


@sites_bp.get("/create")
@protected_route
@can('sites_create')
def create():
    """Mostrar vista para crear un sitio histórico"""
    return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=CreateSiteForm())


@sites_bp.get("/edit/<int:site_id>")
@protected_route
@can('sites_edit')
def edit(site_id: int):
    """Mostrar vista para editar un sitio histórico"""
    site = get_site_by_id(site_id)
    if not site:
        abort(404)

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
        lat=site.lat,
        lng=site.lng,
        province_id=site.province_id,
        city=site.city,
    )

    return render_template(TEMPLATE_FOLDER + "edit.html.jinja", form=form, site=site)


@sites_bp.post("/store")
@protected_route
@can('sites_create')
def store():
    """Crear un sitio histórico"""
    form = CreateSiteForm()
    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=form)

    site = create_site(
        name=form.name.data,
        short_description=form.short_description.data,
        full_description=form.full_description.data,
        conservation_status=form.conservation_status.data,
        inauguration_date=form.inauguration_date.data,
        category_id=form.category_id.data,
        is_visible=form.is_visible.data,
        tags_ids=form.tags_ids.data,
        lat=form.lat.data,
        lng=form.lng.data,
        province_id=form.province_id.data,
        city=form.city.data,
    )

    if site:
        flash("Sitio histórico creado con éxito", "success")
        return redirect(url_for("sites.create"))
    else:
        flash("Error al crear el sitio histórico", "error")
        return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=form)


@sites_bp.post("/update/<int:site_id>")
@protected_route
@can('sites_edit')
def update(site_id: int):
    """Editar un sitio histórico"""
    site = get_site_by_id(site_id)
    if not site:
        abort(404)

    form = CreateSiteForm()
    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + "edit.html.jinja", form=form)

    updated_site = update_site(
        site=site,
        name=form.name.data,
        short_description=form.short_description.data,
        full_description=form.full_description.data,
        conservation_status=form.conservation_status.data,
        inauguration_date=form.inauguration_date.data,
        category_id=form.category_id.data,
        is_visible=form.is_visible.data,
        tags_ids=form.tags_ids.data,
        lat=form.lat.data,
        lng=form.lng.data,
        province_id=form.province_id.data,
        city=form.city.data,
    )

    if updated_site:
        flash("Sitio histórico actualizado con éxito", "success")
        return redirect(url_for("sites.show", site_id=site_id))
    else:
        flash("Error al actualizar el sitio histórico", "error")
        return redirect(url_for("sites.edit", site_id=site_id))


@sites_bp.post("/destroy/<int:site_id>")
@protected_route
@can('sites_destroy')
def destroy(site_id: int):
    """Eliminar un sitio histórico"""
    deleted = delete_site(site_id)
    if deleted:
        flash("Sitio histórico eliminado con éxito", "success")
    else:
        flash("Error al eliminar el sitio histórico. No se encontró el sitio.", "error")
    return redirect(url_for("sites.index"))


@sites_bp.get("/csv")
@protected_route
@can('sites_csv')
def export_to_csv():
    return f"Exportar a CSV"
