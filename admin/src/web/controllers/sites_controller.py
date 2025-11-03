from datetime import datetime

from flask import (
    Blueprint,
    flash,
    render_template,
    request,
    redirect,
    url_for,
    abort,
    make_response,
    g,
)
from src.core.services.sites.sites_to_csv_service import create_csv
from src.core.utils.logging_config import get_logger
from src.core.services.sites.sites_service import (
    create_site,
    get_sites_filtered,
    get_site_by_id,
    update_site,
    delete_site,
    restore_site,
)
from src.core.services.sites.sites_images import store_image, destroy_image, get_site_image_by_id, \
    get_site_images_by_site_id, update_site_image as update_site_image_service
from src.core.services.site_events_services import get_site_events_filtered
from src.web.forms.sites.create import CreateSiteForm
from src.web.forms.sites.edit import EditSiteForm
from src.web.forms.sites.index import FilterSitesForm
from src.web.forms.site_events.index import FilterSiteEventsForm
from src.web.decorators.auth_decorators import can

sites_bp = Blueprint("sites", __name__, url_prefix="/sites")

TEMPLATE_FOLDER = "/pages/sites/"
TEMPLATE_FOLDER_EVENTS = "/pages/site_events/"

logger = get_logger(__name__)


@sites_bp.get("/")
@can("sites_index")
def index():
    """Mostrar vista con un listado de sitios históricos"""
    logger.info(f"Usuario {g.user.email} accedió al listado de sitios")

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
        is_sysadmin=g.user.is_sysadmin,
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
@can("sites_show")
def show(site_id: int):
    """Mostrar vista del sitio histórico con id"""
    site = get_site_by_id(site_id)
    if not site:
        abort(404)

    return render_template(TEMPLATE_FOLDER + "show.html.jinja", site=site)


@sites_bp.get("/create")
@can("sites_create")
def create():
    """Mostrar vista para crear un sitio histórico"""
    return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=CreateSiteForm())


@sites_bp.get("/edit/<int:site_id>")
@can("sites_edit")
def edit(site_id: int):
    """Mostrar vista para editar un sitio histórico"""
    site = get_site_by_id(site_id)
    if not site:
        abort(404)

    # Pre-cargar el formulario con los datos del sitio
    form = EditSiteForm(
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
@can("sites_create")
def store():
    """Crear un sitio histórico"""
    form = CreateSiteForm()
    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=form)

    logger.info(f"Usuario {g.user.email} intentando crear sitio: {form.name.data}")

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
        images=form.images.entries,
        user_id=g.user.id,
    )

    if site:
        logger.info(f"Sitio histórico creado exitosamente - ID: {site.id}, Nombre: {site.name}")
        flash("Sitio histórico creado con éxito", "success")
        return redirect(url_for("sites.create"))
    else:
        logger.error(f"Error al crear sitio histórico para usuario {g.user.email}")
        flash("Error al crear el sitio histórico", "danger")
        return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=form)


@sites_bp.post("/update/<int:site_id>")
@can("sites_edit")
def update(site_id: int):
    """Editar un sitio histórico"""
    site = get_site_by_id(site_id)
    if not site:
        abort(404)

    form = EditSiteForm()
    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + "edit.html.jinja", form=form, site=site)

    logger.info(f"Usuario {g.user.email} actualizando sitio ID: {site_id}")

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
        user_id=g.user.id,
    )

    if updated_site:
        logger.info(f"Sitio histórico actualizado exitosamente - ID: {site_id}")
        flash("Sitio histórico actualizado con éxito", "success")
        return redirect(url_for("sites.show", site_id=site_id))
    else:
        logger.error(f"Error al actualizar sitio histórico ID: {site_id}")
        flash("Error al actualizar el sitio histórico", "error")
        return redirect(url_for("sites.edit", site_id=site_id))


@sites_bp.post("/destroy/<int:site_id>")
@can("sites_destroy")
def destroy(site_id: int):
    """Eliminar un sitio histórico"""
    logger.info(f"Usuario {g.user.email} eliminando sitio ID: {site_id}")

    deleted = delete_site(site_id, user_id=g.user.id)
    if deleted:
        logger.info(f"Sitio histórico eliminado exitosamente - ID: {site_id}")
        flash("Sitio histórico eliminado con éxito", "success")
    else:
        logger.warning(f"Intento de eliminar sitio inexistente - ID: {site_id}")
        flash("Error al eliminar el sitio histórico. No se encontró el sitio.", "error")
    return redirect(url_for("sites.index"))


@sites_bp.post("/restore/<int:site_id>")
@can("sites_restore")
def restore(site_id: int):
    """Eliminar un sitio histórico"""
    logger.info(f"Usuario {g.user.email} restaurando sitio ID: {site_id}")

    restored = restore_site(site_id, user_id=g.user.id)

    if restored:
        logger.info(f"Sitio histórico restaurado exitosamente - ID: {site_id}")
        flash("Sitio histórico restaurado con éxito", "success")
    else:
        logger.warning(f"Intento de restaurar sitio inexistente - ID: {site_id}")
        flash(
            "Error al restaurar el sitio histórico. No se encontró el sitio.", "error"
        )
    return redirect(url_for("sites.index"))


@sites_bp.get("/csv")
@can("sites_csv")
def export_to_csv():
    """Exportar sitios filtrados a CSV"""
    logger.info(f"Usuario {g.user.email} exportando sitios a CSV")

    # Crear el formulario con los argumentos de la request (igual que en index)
    form = FilterSitesForm(request.args)

    # Obtener todos los sitios filtrados (con paginación)
    sites = get_sites_filtered(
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
        is_sysadmin=g.user.is_sysadmin,
    )

    csv = create_csv(sites)
    response = make_response(csv)

    # Configurar headers para descarga de archivo CSV
    filename = f"sitios_{datetime.now().strftime('%Y%m%d_%H%M')}.csv"
    response.headers["Content-Type"] = "text/csv; charset=utf-8"
    response.headers["Content-Disposition"] = f"attachment; filename={filename}"

    return response


@sites_bp.get("/images/<int:site_id>")
@can("sites_index")
def index_site_images(site_id: int):
    """Mostrar vista para listar imágenes de un sitio histórico"""
    site = get_site_by_id(site_id)
    if not site:
        abort(404)
    images = get_site_images_by_site_id(site_id)
    return render_template(
        TEMPLATE_FOLDER + "images/index.html.jinja",
        images=images,
        site=site,
    )


@sites_bp.get("/images/create/<int:site_id>")
@can("sites_create")
def create_site_images(site_id: int):
    """Mostrar vista para crear imágenes de un sitio histórico"""
    site = get_site_by_id(site_id)
    if not site:
        abort(404)
    return render_template(
        TEMPLATE_FOLDER + "images/create.html.jinja",
        site=site,
        site_id=site_id,
    )


@sites_bp.post("/images/store/<int:site_id>")
@can("sites_create")
def store_site_images(site_id: int):
    """Guardar imágenes de un sitio histórico"""
    logger.info(f"Usuario {g.user.email} subiendo imágenes para sitio {site_id}")

    # Obtener el sitio
    site = get_site_by_id(site_id)
    if not site:
        abort(404)

    # Obtener los datos del formulario
    image = request.files.get("image")
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()

    # Validar que se haya ingresado un título
    if not title:
        flash("El título de la imagen es obligatorio.", "error")
        return redirect(url_for("sites.create_site_images", site_id=site_id))

    # Validar longitud del título
    if len(title) > 255:
        flash("El título no puede superar los 255 caracteres.", "error")
        return redirect(url_for("sites.create_site_images", site_id=site_id))

    # Validar que se haya subido una imagen
    if not image or image.filename == "":
        flash("Debes seleccionar una imagen.", "error")
        return redirect(url_for("sites.create_site_images", site_id=site_id))

    # Validar la imagen
    if not validate_single_image(image):
        return redirect(url_for("sites.create_site_images", site_id=site_id))

    # Por ahora solo mostramos la información
    logger.info(f"Procesando imagen para sitio {site_id}")
    logger.info(f"Título: {title}")
    logger.info(f"Archivo: {image.filename}")
    logger.info(f"Descripción: {description}")

    print(site_id, title, description)
    success = store_image(site_id, title, description, image)
    if not success:
        flash(f"Error al guardar la imagen o Ya tiene 10 imágenes.", "warning")
        return redirect(url_for("sites.create_site_images", site_id=site_id))

    flash(f"Se procesó la imagen correctamente.", "success")
    return redirect(url_for("sites.index_site_images", site_id=site_id))


@sites_bp.post("/images/destroy/<int:site_id>/<int:image_id>")
@can("sites_destroy")
def destroy_site_image(site_id: int, image_id: int):
    """Eliminar una imagen de un sitio histórico"""
    success = destroy_image(image_id)
    if not success:
        flash(f"Error al eliminar la imagen", "warning")
        return redirect(url_for("sites.index_site_images", site_id=site_id))

    flash(f"Se eliminó la imagen correctamente.", "success")
    return redirect(url_for("sites.index_site_images", site_id=site_id))


@sites_bp.get("/images/update/<int:image_id>")
@can("sites_edit")
def index_site_image(image_id: int):
    """Actualizar una imagen de un sitio histórico"""
    site_image = get_site_image_by_id(image_id)
    count_images = len(site_image.site.images)
    if not site_image:
        abort(404)

    return render_template(
        TEMPLATE_FOLDER + "images/update.html.jinja",
        image=site_image,
        image_id=image_id,
        count_images=count_images,
    )


@sites_bp.post("/images/update/<int:image_id>")
@can("sites_edit")
def update_site_image(image_id: int):
    """Actualizar una imagen de un sitio histórico"""
    site_image = get_site_image_by_id(image_id)
    if not site_image:
        abort(404)

    updated_image = update_site_image_service(
        title=request.form.get("title", "").strip(),
        description=request.form.get("description", "").strip(),
        is_cover=bool(request.form.get("is_cover", False)),
        order=int(request.form.get("order", 0)),
        image_id=image_id,
    )

    if not updated_image:
        flash(f"Error al actualizar la imagen", "warning")
        return redirect(url_for("sites.index_site_images", site_id=site_image.site_id))

    flash(f"Se actualizó la imagen correctamente.", "success")
    return redirect(url_for("sites.index_site_images", site_id=site_image.site_id))


@sites_bp.get("/modifs/<int:site_id>")
@can("sites_modifs_index")
def modifs(site_id: int):
    """Historial de modificaciones de un sitio histórico"""

    form = FilterSiteEventsForm(request.args)

    site = get_site_by_id(site_id)
    if not site:
        abort(404)

    # TODO Ingresar tambien dates y hacerlo con el form

    # Get date values safely

    # Convert date objects to strings

    events = get_site_events_filtered(
        site_id,
        page=int(request.args.get("page", "1")),
        event_type=form.event_type.data,
        user_id=form.user_id.data,
        from_date=str(form.date_from.data),
        to_date=str(form.date_to.data),
    )

    return render_template(
        TEMPLATE_FOLDER_EVENTS + "index.html.jinja",
        site_events_items=events,
        form=form,
        site_id=site_id,
        site_name=site.name,
    )


def validate_single_image(image):
    """Validar una sola imagen"""
    MAX_SIZE = 5 * 1024 * 1024  # 5MB

    # Validar tipo de archivo
    if not image.filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        flash(
            f"El archivo {image.filename} no es una imagen válida. Solo se permiten JPG, PNG y WebP.",
            "error",
        )
        return False

    # Validar tamaño (5MB máximo)
    image.seek(0, 2)  # Ir al final del archivo
    size = image.tell()
    image.seek(0)  # Volver al inicio

    if size > MAX_SIZE:
        flash(f"El archivo {image.filename} es demasiado grande (máximo 5MB).", "error")
        return False

    return True
