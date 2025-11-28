import csv
import io


def create_csv(sites):
    # Crear un buffer de memoria para el CSV
    output = io.StringIO()
    writer = csv.writer(output, delimiter=",", quoting=csv.QUOTE_NONNUMERIC)

    # Escribir encabezados
    writer.writerow(
        [
            "ID",
            "Nombre",
            "Descripción Corta",
            "Descripción Completa",
            "Estado de Conservación",
            "Año de Inauguración",
            "Categoría",
            "Visible",
            "Activo",
            "Latitud",
            "Longitud",
            "Tags (Slugs)",
            "Cantidad de Tags",
            "Fecha de Creación",
            "Fecha de Actualización",
        ]
    )

    # Escribir datos de los sitios
    for site in sites:
        # Obtener información detallada de tags
        if site.tags:
            # Ordenar tags por nombre para consistencia
            sorted_tags = sorted(site.tags, key=lambda tag: tag.name)
            tags_slugs = ";".join([tag.slug for tag in sorted_tags])
            tags_count = len(site.tags)
        else:
            tags_slugs = ""
            tags_count = 0

        # Obtener nombre de categoría
        category_name = site.category.name if site.category else ""

        writer.writerow(
            [
                site.id,
                site.name,
                site.short_description,
                site.full_description,
                site.conservation_status.value,
                site.inauguration_date,
                category_name,
                "Sí" if site.is_visible else "No",
                "Sí" if site.is_active else "No",
                site.lat,
                site.lng,
                tags_slugs,
                tags_count,
                site.created_at.isoformat(),
                site.updated_at.isoformat(),
            ]
        )

    # Crear la respuesta
    output.seek(0)
    return output.getvalue()
