from dataclasses import dataclass
from flask import render_template

@dataclass
class HttpError:
    code: int
    message: str
    description: str

def not_found(error):
    return render_template('http_error.html', error=HttpError(
        code=404,
        message='Página no encontrada',
        description='Lo sentimos, la página que estás buscando no existe.',
    )), 404
