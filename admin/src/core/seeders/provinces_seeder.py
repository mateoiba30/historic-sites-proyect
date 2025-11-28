from src.core.models.provinces import Province
from src.core.utils.db import db


def run():
    provinces = [
        Province(name="buenos-aires", slug="Buenos Aires"),
        Province(name="catamarca", slug="Catamarca"),
        Province(name="chaco", slug="Chaco"),
        Province(name="chubut", slug="Chubut"),
        Province(
            name="ciudad-autonoma-de-buenos-aires",
            slug="Ciudad Autónoma de Buenos Aires",
        ),
        Province(name="cordoba", slug="Córdoba"),
        Province(name="corrientes", slug="Corrientes"),
        Province(name="entre-rios", slug="Entre Ríos"),
        Province(name="formosa", slug="Formosa"),
        Province(name="jujuy", slug="Jujuy"),
        Province(name="la-pampa", slug="La Pampa"),
        Province(name="la-rioja", slug="La Rioja"),
        Province(name="mendoza", slug="Mendoza"),
        Province(name="misiones", slug="Misiones"),
        Province(name="neuquen", slug="Neuquén"),
        Province(name="rio-negro", slug="Río Negro"),
        Province(name="salta", slug="Salta"),
        Province(name="san-juan", slug="San Juan"),
        Province(name="san-luis", slug="San Luis"),
        Province(name="santa-cruz", slug="Santa Cruz"),
        Province(name="santa-fe", slug="Santa Fe"),
        Province(name="santiago-del-estero", slug="Santiago del Estero"),
        Province(name="tierra-del-fuego", slug="Tierra del Fuego"),
        Province(name="tucuman", slug="Tucumán"),
    ]

    for province in provinces:
        exists = db.session.query(Province).filter_by(name=province.name).first()
        if not exists:
            db.session.add(province)
    db.session.commit()
