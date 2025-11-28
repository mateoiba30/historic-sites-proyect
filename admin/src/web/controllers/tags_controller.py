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

from src.core.services.tags_service import (
    create_tag,
    delete_tag,
    find_by_id,
    get_tags_filtered,
    restore_tag,
    update_tag,
)
from src.web.decorators.auth_decorators import can
from src.web.forms.tags.create import CreateTagForm
from src.web.forms.tags.index import FilterTagsForm
from src.web.forms.tags.update import UpdateTagForm

tags_bp = Blueprint("tags", __name__, url_prefix="/tags")

TEMPLATE_FOLDER = "/pages/tags/"


@tags_bp.get("/")
@can("tags_index")
def index():
    """Mostrar vista con un listado de tags."""
    tags_pagination = get_tags_filtered(
        current_user=g.user,
        name=request.args.get("name"),
        order_by=request.args.get("order_by", "name:asc"),
        page=int(request.args.get("page", "1")),
    )

    args = request.args.to_dict()
    args.pop("page", None)

    return render_template(
        TEMPLATE_FOLDER + "index.html.jinja",
        form=FilterTagsForm(request.args),
        pagination=tags_pagination,
        args=args,
    )


@tags_bp.get("/create")
@can("tags_create")
def create():
    """Mostrar vista para crear un tag."""
    return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=CreateTagForm())


@tags_bp.get("/edit/<int:tag_id>")
@can("tags_edit")
def edit(tag_id: int):
    """Mostrar vista para editar un tag."""
    tag = find_by_id(tag_id)

    if not tag:
        return abort(404)

    form = UpdateTagForm(obj=tag, current_tag=tag)
    return render_template(TEMPLATE_FOLDER + "edit.html.jinja", form=form, tag=tag)


@tags_bp.post("/store")
@can("tags_create")
def store():
    """Crear un tag."""
    form = CreateTagForm()

    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=form)

    ok, msg = create_tag(name=form.name.data)

    if not ok:
        flash(msg, "danger")
        return render_template(TEMPLATE_FOLDER + "create.html.jinja", form=form)

    flash(msg, "success")
    return redirect(url_for("tags.create"))


@tags_bp.post("/update/<int:tag_id>")
@can("tags_edit")
def update(tag_id: int):
    """Editar un tag."""
    tag = find_by_id(tag_id)
    if not tag or (not tag.is_active and not g.user.is_sysadmin):
        abort(404)

    form = UpdateTagForm(current_tag=tag)
    if not form.validate_on_submit():
        return render_template(TEMPLATE_FOLDER + "edit.html.jinja", form=form, tag=tag)

    ok, msg = update_tag(g.user, tag, form.name.data)

    if not ok:
        flash(msg, "danger")
        return render_template(TEMPLATE_FOLDER + "edit.html.jinja", form=form, tag=tag)

    flash(msg, "success")
    return redirect(url_for("tags.index"))


@tags_bp.post("/destroy/<int:tag_id>")
@can("tags_destroy")
def destroy(tag_id: int):
    """Eliminar un tag."""
    tag = find_by_id(tag_id)
    if not tag or not tag.is_active:
        abort(404)

    ok, msg = delete_tag(tag)

    flash(msg, "success" if ok else "danger")
    return redirect(url_for("tags.index"))


@tags_bp.post("/restore/<int:tag_id>")
@can("tags_restore")
def restore(tag_id: int):
    """Restaurar un tag eliminado."""
    tag = find_by_id(tag_id)
    if not tag:
        abort(404)
    if tag.is_active:
        abort(400)

    ok, msg = restore_tag(tag)

    flash(msg, "success" if ok else "danger")
    return redirect(url_for("tags.index"))
