from datetime import datetime
from geoalchemy2 import WKTElement
from src.core.utils.db import db
from src.core.models.sites import Site, ConservationStatus
from src.core.models.provinces import Province
from src.core.models.site_categories import SiteCategory

def run():
    # Obtener relaciones necesarias
    misiones = db.session.query(Province).filter_by(slug="Misiones").first()
    santa_cruz = db.session.query(Province).filter_by(slug="Santa Cruz").first()

    # Categorías ejemplo (debe existir al menos una)
    cat_natural = db.session.query(SiteCategory).first()
    if not cat_natural:
        print("Debe existir al menos una categoría en la tabla site_categories")
        return

    sites = [
        Site(
            name="Cataratas del Iguazú",
            city="Puerto Iguazú",
            province=misiones,
            short_description="Maravilla natural del mundo",
            full_description="Las Cataratas del Iguazú son un conjunto de cataratas en el río Iguazú...",
            location=WKTElement("POINT(-54.4431 -25.6868)", srid=4326),
            conservation_status=ConservationStatus.GOOD,
            inauguration_date=int(datetime(1984, 1, 1).timestamp()),
            category=cat_natural,
            is_visible=True,
            is_active=True
        ),
        Site(
            name="Glaciar Perito Moreno",
            city="El Calafate",
            province=santa_cruz,
            short_description="El glaciar más famoso de la Patagonia",
            full_description="El Glaciar Perito Moreno es uno de los glaciares más importantes del Parque Nacional Los Glaciares...",
            location=WKTElement("POINT(-72.8777 -50.4962)", srid=4326),
            conservation_status=ConservationStatus.GOOD,
            inauguration_date=int(datetime(1937, 1, 1).timestamp()),
            category=cat_natural,
            is_visible=True,
            is_active=True
        )
    ]

    for site in sites:
        exists = db.session.query(Site).filter_by(name=site.name).first()
        if not exists:
            db.session.add(site)

    db.session.commit()
    print("Seeder de sites ejecutado correctamente.")
