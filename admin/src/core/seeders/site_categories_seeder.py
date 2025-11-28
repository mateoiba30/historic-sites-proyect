from src.core.models.site_categories import SiteCategory
from src.core.utils.db import db


def run():
    categories = [
        SiteCategory(name="Arquitectura"),
        SiteCategory(name="Infraestructura"),
        SiteCategory(name="Sitio arqueológico"),
        SiteCategory(name="Monumento histórico"),
        SiteCategory(name="Museo"),
        SiteCategory(name="Edificio religioso"),
        SiteCategory(name="Espacio cultural"),
        SiteCategory(name="Parque histórico"),
        SiteCategory(name="Fortaleza"),
        SiteCategory(name="Puente histórico"),
        SiteCategory(name="Sitio industrial"),
        SiteCategory(name="Zona patrimonial"),
        SiteCategory(name="Plaza o espacio público"),
        SiteCategory(name="Sitio conmemorativo"),
        SiteCategory(name="Edificio gubernamental"),
        SiteCategory(name="Residencia histórica"),
        SiteCategory(name="Sitio militar"),
        SiteCategory(name="Yacimiento paleontológico"),
        SiteCategory(name="Ruta o camino histórico"),
    ]

    for category in categories:
        exists = db.session.query(SiteCategory).filter_by(name=category.name).first()
        if not exists:
            db.session.add(category)

    db.session.commit()
