# histori.ar.

## Diagrama de la base de datos

![Diagrama de la base de datos (07-10-2025)](.readme_assets/pds.png)


## Estructura del Proyecto

La estructura del proyecto está diseñada para separar responsabilidades, manteniendo una clara distinción entre la lógica de negocio y la aplicación web.

- `src/`: directorio principal que contiene todo el código fuente de la aplicación
    - `cli/`: contiene comandos de consola personalizados para facilitar tareas de desarrollo, como inicializar la base de datos o ejecutar _seeders_.
    - `core/`: encapsula toda la lógica de negocio, siendo completamente independiente de la aplicaciń web de administración.
        - `factories/`: contiene _factories_ para generar datos de prueba de los modelos, útiles para poblar la base de datos rápidamente durante el desarrollo.
        - `models/`: define las entidades de la aplicación a través de los modelos de SQLAlchemy, que se mapean directamente a las tablas de la base de datos.
        - `seeders/`: scripts encargados de poblar la base de datos con datos iniciales o de prueba, como roles, permisos o usuarios por defecto.
        - `services/`: implementa los casos de uso y la lógica de negocio. Interactúa con los modelos para realizar operaciones sobre los datos.
        - `utils/`: módulos de utilidad y configuración compartidos en `core`, como la inicialización de la base de datos (`db.py`) o la configuración de la aplicación (`config.py`).
    - `web/`: contiene todos los elementos relacionados con la aplicación web de administración, gestionando las rutas, las vistas y las interacciones con el usuario.
        - `controllers/`: define los _Blueprints_ de Flask que agrupan las rutas de la aplicación por funcionalidad (ej. `users_controller.py`, `sites_controller.py`, etc.).
        - `decorators/`: decoradores personalizados que añaden funcionalidades a las rutas, como la verificación de permisos o la autenticación de usuarios.
        - `forms/`: define los formularios de la aplicación utilizando la librería WTForms, gestionando su validación y renderizado.
        - `handlers/`: contiene los manejadores de errores, como las páginas para los errores 404 o 500.
        - `middlewares/`: gestionan las peticiones antes de que lleguen a la vista o después de que la vista genere una respuesta, ideales para tareas como la autenticación global.
        - `templates/`: almacena las plantillas de Jinja2.
            - `components/`: fragmentos genéricos y reutilizables de la interfaz, como la barra de navegación, alertas o campos de formulario.
            - `features/`: componentes más complejos y específicos de una funcionalidad, pero que pueden ser reutilizados en distintas páginas.
            - `layouts/`: estructuras base de las páginas HTML (`app.html.jinja`, `auth.html.jinja`).
            - `pages/`: vistas completas que son renderizadas por los controladores. Se organizan en subcarpetas con el nombre del módulo o _Blueprint_ al que pertenecen.
                - _`«module»/`_: cada una de estas subcarpetas debería representar a un controlador (`Blueprint`). Además, vamos a intentar que cada uno de los archivos tenga el mismo nombre que la función del controlador que lo llama.
                    - `create.jinja`: representa la vista para crear un recurso.
                    - `edit.jinja`: representa la vista para editar un recurso.
                    - `index.jinja`: representa la vista para listar todos los elementos de un recurso.
                    - `show.jinja`: representa la vista para ver a un elemento específico de un recurso.
        - `__init__.py`: punto de entrada de la aplicación web donde se inicializa la instancia de Flask, se registran los _Blueprints_, y se configura la aplicación.
- `static/`: contiene los archivos estáticos que utiliza la aplicación web, como hojas de estilo CSS, archivos JavaScript e imágenes.
- `tests/`: directorio destinado a contener todas las pruebas unitarias y de integración de la aplicación para garantizar su correcto funcionamiento.
- `main.py`: punto de entrada principal para ejecutar la aplicación Flask.
- `docker-compose.yml`: define los servicios, redes y volúmenes para el entorno de desarrollo con Docker.
- `pyproject.toml` y `poetry.lock`: gestionan las dependencias del proyecto y sus versiones utilizando Poetry.


## Convención de nombres para acciones CRUD

Para estandarizar el manejo de las operaciones CRUD sobre los recursos, el proyecto adopta una convención de nomenclatura inspirada en el framework _Laravel_. Esto aporta una gran predictibilidad y consistencia, permitiendonos localizar rápidamente el código relevante.

Las siete acciones estándar son:
- `index`: muestra un listado de los recursos.
- `show`: muestra un recurso específico en detalle.
- `create`: muestra el formulario para crear un nuevo recurso.
- `store`: valida y guarda en la base de datos el nuevo recurso enviado desde el formulario `create`. No tiene una vista asociada directamente.
- `edit`: muestra el formulario con los datos existentes para editar un recurso.
- `update`: valida y actualiza en la base de datos el recurso existente enviado desde el formulario `edit`. Tampoco tiene una vista.
- `destroy`: elimina un recurso específico.

Además, incorporamos una acción adicional:
- `restore`: recupera un recurso eliminado específico.

### Uso en el proyecto

Esta convención se aplica de manera consistente en la estructura de controladores, vistas y formularios. Si tomamos como ejemplo el módulo de **Usuarios** (`users`), la relación sería la siguiente:

- En `users_controller.py` se define un _Blueprint_ con el nombre `users` y todas sus rutas tienen el prefix `users/`.
- Dentro de `users_controller.py` la función `def index()` renderiza la vista del listado de usuarios. Esta vista está en el archivo `tempaltes/pages/users/index.html.jinja`.

Al seguir esta estructura, se puede deducir rápidamente la ubicación de una vista o un formulario simplemente conociendo el módulo y la acción que necesita modificar, agilizando significativamente el desarrollo y el mantenimiento.


## Comandos Utiles

- Instalar dependencias: `shell poetry install`
- Activar el entorno virtual: `source .venv/bin/activate`
- Reiniciar la base de datos _(eliminar y reconstruir las tablas)_: `flask --app main.py db-reset`
    - Las opciones `--seed` o `-s` _seedean_ la base de datos luego de reconstruirla: `flask --app main.py db-reset -s`
- _Seedear_ la base de datos: `flask --app main.py db-seed`
- **Levantar la aplicación `flask --app main.py run --debug`**
    - http://localhost:5000/: home del portal de administración.
    - http://localhost:5000/api/docs: documentación de la API con Swagger-UI.
    - http://localhost:5000/api/docs/openapi.json: especificación OpenAPI.
- - **Levantar la aplicación usando HTTPS `flask --app main.py run --debug --cert adhoc`**
    - https://localhost:5000/: contiene el back-office.

### Docker

- Construir y levantar el contenedor de docker _(la primera vez)_: `docker compose up --build`
- Levantar el contenedor de docker: `docker compose up --build`
- Para conectarse al contenedor de la db:
  - `docker ps`
  - buscamos el id del contenedor
  - ejecutamos `psql -h localhost -p 5432 -U postgres -d "proyecto-db"`
  - hacemos `\dt` para ver las tablas que hay
  - operamos normalmente con `select \* from tabla`, por ejemplo


## Usuarios precargados en el sistema

- System admin:
  - correo: `sysadmin@example.com`
  - contraseña: `password123`
- Administrador:
  - correo: `admin@example.com`
  - contraseña: `password123`
- Editor:
  - correo: `editor@example.com`
  - contraseña: `password123`
- Moderador:
  - correo: `modeartor@example.com`
  - contraseña: `password123`
