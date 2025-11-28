from flask import Blueprint, flash, g, redirect, render_template, request, url_for

from src.core.services import feature_flags_services as flags
from src.web.decorators.auth_decorators import can

# Creamos el blueprint (módulo de rutas)
feature_flags_bp = Blueprint("feature_flags", __name__, url_prefix="/feature-flags")

# Carpeta donde están los templates HTML relacionados a feature flags
TEMPLATE_FOLDER = "/pages/feature_flags/"


@feature_flags_bp.route("/")
@can("feature_flag_index")
def index():
    """Mostrar la lista de todos los feature flags."""
    # Pedimos todos los flags al servicio
    all_flags = flags.list_flags()

    return render_template(
        TEMPLATE_FOLDER + "index.html.jinja",
        flags=all_flags,
    )


@feature_flags_bp.route("/<string:name>/toggle", methods=["POST"])
@can("feature_flag_toggle")
def toggle(name):
    """Activar o desactivar un feature flag."""
    user_id = g.user.id
    flag = flags.get_flag(name)
    maintenance_message = request.form.get("maintenance_message")

    # Validar que maintenance_message sea obligatorio al activar portal_maintenance_mode
    if flag.name == "portal_maintenance_mode" and not flag.is_active:
        if not maintenance_message or not maintenance_message.strip():
            flash(
                "El motivo del mantenimiento es obligatorio al activar el modo de mantenimiento del portal.",
                "danger",
            )
            return redirect(url_for("feature_flags.index"))

        # Validar longitud máxima del mensaje (255 caracteres)
        if len(maintenance_message.strip()) > 255:
            flash(
                "El mensaje de mantenimiento no puede exceder 255 caracteres.", "danger"
            )
            return redirect(url_for("feature_flags.index"))

    # Validar que maintenance_message sea obligatorio al activar admin_maintenance_mode
    if flag.name == "admin_maintenance_mode" and not flag.is_active:
        if not maintenance_message or not maintenance_message.strip():
            flash(
                "El motivo del mantenimiento es obligatorio al activar el modo de mantenimiento del sistema de administración.",
                "danger",
            )
            return redirect(url_for("feature_flags.index"))

        # Validar longitud máxima del mensaje (255 caracteres)
        if len(maintenance_message.strip()) > 255:
            flash(
                "El mensaje de mantenimiento no puede exceder 255 caracteres.", "danger"
            )
            return redirect(url_for("feature_flags.index"))

    try:
        flags.toggle_flag(flag, user_id, maintenance_message)
        flash(f"Feature flag '{flag.name}' actualizado correctamente.", "success")
    except ValueError as e:
        flash(str(e), "danger")

    return redirect(url_for("feature_flags.index"))
