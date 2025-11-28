from flask import (
    Blueprint,
    abort,
    flash,
    g,
    redirect,
    render_template,
    request,
    url_for,
)

from src.core.services.sites.site_images_service import (
    destroy_image,
    get_site_image_by_id,
    get_site_images_by_site_id,
    store_image,
)
from src.core.services.sites.site_images_service import (
    update_site_image as update_site_image_service,
)
from src.core.services.sites.sites_service import get_site_by_id
from src.core.utils.logging_config import get_logger
from src.web.controllers.sites.sites_controller import (
    TEMPLATE_FOLDER as SITES_TEMPLATE_FOLDER,
)
from src.web.decorators.auth_decorators import can

site_images_bp = Blueprint("images", __name__, url_prefix="/<int:site_id>/images")

TEMPLATE_FOLDER = SITES_TEMPLATE_FOLDER + "images/"

logger = get_logger(__name__)


@site_images_bp.get("/")
@can("sites_index")
def index(site_id: int):
    """Mostrar vista para listar imágenes de un sitio histórico."""
    site = get_site_by_id(site_id)
    if not site:
        abort(404)
    images = get_site_images_by_site_id(site_id)
    return render_template(
        TEMPLATE_FOLDER + "index.html.jinja", images=images, site=site
    )


@site_images_bp.get("/create")
@can("sites_create")
def create(site_id: int):
    """Mostrar vista para crear imágenes de un sitio histórico."""
    site = get_site_by_id(site_id)
    if not site:
        abort(404)
    return render_template(
        TEMPLATE_FOLDER + "create.html.jinja", site=site, site_id=site_id
    )


@site_images_bp.get("/update/<int:image_id>")
@can("sites_edit")
def edit(_site_id: int, image_id: int):
    """Actualizar una imagen de un sitio histórico."""
    site_image = get_site_image_by_id(image_id)
    count_images = len(site_image.site.images)
    if not site_image:
        abort(404)

    return render_template(
        TEMPLATE_FOLDER + "edit.html.jinja",
        image=site_image,
        image_id=image_id,
        count_images=count_images,
    )


@site_images_bp.post("/store")
@can("sites_create")
def store(site_id: int):
    """Guardar imágenes de un sitio histórico."""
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
        return redirect(url_for("sites.images.create", site_id=site_id))

    # Validar longitud del título
    if len(title) > 255:
        flash("El título no puede superar los 255 caracteres.", "error")
        return redirect(url_for("sites.images.create", site_id=site_id))

    # Validar que se haya subido una imagen
    if not image or image.filename == "":
        flash("Debes seleccionar una imagen.", "error")
        return redirect(url_for("sites.images.create", site_id=site_id))

    # Validar la imagen
    if not validate_single_image(image):
        return redirect(url_for("sites.images.create", site_id=site_id))

    # Por ahora solo mostramos la información
    logger.info(f"Procesando imagen para sitio {site_id}")
    logger.info(f"Título: {title}")
    logger.info(f"Archivo: {image.filename}")
    logger.info(f"Descripción: {description}")

    success = store_image(site_id, title, description, image)
    if not success:
        flash("Error al guardar la imagen o Ya tiene 10 imágenes.", "warning")
        return redirect(url_for("sites.images.create", site_id=site_id))

    flash("Se procesó la imagen correctamente.", "success")
    return redirect(url_for("sites.images.index", site_id=site_id))


@site_images_bp.post("/update/<int:image_id>")
@can("sites_edit")
def update(_site_id: int, image_id: int):
    """Actualizar una imagen de un sitio histórico."""
    site_image = get_site_image_by_id(image_id)

    if not site_image:
        abort(404)

    updated_image = update_site_image_service(
        title=request.form.get("title", "").strip(),
        description=request.form.get("description", "").strip(),
        is_cover=bool(request.form.get("is_cover", site_image.is_cover)),
        order=int(request.form.get("order", 0)),
        image_id=image_id,
    )

    if not updated_image:
        flash("Error al actualizar la imagen", "warning")
        return redirect(url_for("sites.images.index", site_id=site_image.site_id))

    flash("Se actualizó la imagen correctamente.", "success")
    return redirect(url_for("sites.images.index", site_id=site_image.site_id))


@site_images_bp.post("/destroy/<int:image_id>")
@can("sites_destroy")
def destroy(site_id: int, image_id: int):
    """Eliminar una imagen de un sitio histórico."""
    success = destroy_image(image_id)
    if not success:
        flash("Error al eliminar la imagen", "warning")
        return redirect(url_for("sites.images.index", site_id=site_id))

    flash("Se eliminó la imagen correctamente.", "success")
    return redirect(url_for("sites.images.index", site_id=site_id))


def validate_single_image(image):
    """Validar una sola imagen."""
    file_max_size = 5 * 1024 * 1024  # 5MB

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

    if size > file_max_size:
        flash(f"El archivo {image.filename} es demasiado grande (máximo 5MB).", "error")
        return False

    return True
