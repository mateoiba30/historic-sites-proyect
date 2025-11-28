import uuid
from datetime import datetime
from os import fstat
from pathlib import Path

from flask import current_app


def upload_image(
    image, folder: str = "sites_photos", site_id: int | None = None
) -> str:
    """
    Subir una imagen a Minio con un UID aleatorio.

    Args:
        image: Archivo de imagen a subir
        folder: Carpeta donde guardar la imagen (default: "images")

    Returns:
        str: URL de la imagen subida
    """
    if not image or not image.filename:
        msg = "No se proporcionó una imagen válida"
        raise ValueError(msg)

    # Generar UID único
    uid = str(uuid.uuid4())

    # Obtener extensión del archivo original
    file_extension = "".join(Path(image.filename).suffixes).lower()

    # Generar nombre único del archivo
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{site_id}_{uid}{file_extension}"

    # Crear ruta completa
    object_name = f"{folder}/{filename}"

    try:
        # Subir a Minio
        bucket_name = current_app.config.get("MINIO_BUCKET")

        # Asegurar que el bucket existe
        if not current_app.storage.bucket_exists(bucket_name):
            current_app.storage.make_bucket(bucket_name)

        # Subir el archivo
        current_app.storage.put_object(
            bucket_name=bucket_name,
            object_name=object_name,
            data=image,
            length=fstat(image.fileno()).st_size,
            content_type=image.content_type,
        )

        return object_name

    except Exception as e:
        current_app.logger.exception(f"Error al subir imagen: {e!s}")
        msg = f"Error al subir la imagen: {e!s}"
        raise Exception(msg) from e


def delete_image(image_url: str) -> bool:
    """
    Eliminar una imagen de Minio.

    Args:
        image_url: URL de la imagen a eliminar

    Returns:
        bool: True si se eliminó correctamente, False en caso contrario

    """
    try:
        # Extraer el nombre del objeto de la URL
        # Formato esperado: http://server/bucket/folder/filename
        url_parts = image_url.split("/")
        if len(url_parts) < 4:
            return False

        bucket_name = url_parts[-3]
        object_name = "/".join(url_parts[-2:])

        # Eliminar el objeto
        current_app.storage.remove_object(bucket_name, object_name)

        return True

    except Exception as e:
        current_app.logger.exception(f"Error al eliminar imagen {image_url}: {e!s}")
        return False


def get_presigned_image_url(image_url: str) -> str:
    """Genera una URL pre-firmada para acceder a la imagen almacenada."""
    client = current_app.storage
    return client.presigned_get_object(
        bucket_name=current_app.config["MINIO_BUCKET"],
        object_name=image_url,
    )
