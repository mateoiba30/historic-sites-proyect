## Estructura del proyecto

- `src/`
  - `core/`: toda la lógica de negocio. Independiente de la aplicación web de administración.
    - `utils/`: functiones y utilidades genéricas varias.
      - `db.py`: instancia única con la conexión a la base de datos.
    - `models/`: modelos que representan las entidades de la base de datos.
    - `services/`: implementa la lógica de negocio de la aplicación. Define operaciones y reglas sobre los modelos (validaciones, cálculos, etc.).
  - `web/`: lógica de la aplicación web de administración.
    - `controllers/`: contiene los blueprints que definen las rutas.
    - `handlers/`: manejadores de errores.
    - `templates/`:
      - `components/`: componentes genéricos y atómicos.
      - `layouts/`: layouts principales de la aplicación.
      - `pages/`: vistas que son llamadas directamente por los controladores mediante `render_template`.
        - _`«module»/`_: cada una de estas subcarpetas debería representar a un controlador (`Blueprint`). Además, vamos a intentar que cada uno de los archivos tenga el mismo nombre que la función del controlador que lo llama.
          - `create.jinja`: representa la vista para crear un recurso.
          - `edit.jinja`: representa la vista para editar un recurso.
          - `index.jinja`: representa la vista para listar todos los elementos de un recurso.
          - `view.jinja`: represnta la vista para ver a un elemento específico de un recurso.
    - `__init__.py`: inicializa el servidor web.
- `static/`: contiene archivos estáticos como podrían ser hojas de estilo CSS o scripts de JavaScript.
- `tests/`: contiene los tests de la aplicación.

## Comandos Utiles

Tirar poetry install

Activar el entorno virtual con: source .venv/bin/activate

docker-compose up --build la primera vez para que se generen los contenedores de la bd y pdgadmin
crear el .env a la altura del docker-compose.yml con los datos necesarios

Para conectarse al contenedor de la db hacemos

- docker ps
- buscamos el id del contenedor
- ejecutamos 'psql -h localhost -p 5432 -U postgres -d "proyecto-db"'
- hacemos \dt para ver las tablas que hay
- operamos normalmente con select \* from tabla, por ejemplo

Para correr el main.py ejecutamos python main.py

Para hacer una operacion de prueba, nos dirijimos a

- http://localhost:5000/prueba/
- llenamos el form y le damos a save
- Nos dirijimos a http://localhost:5000/prueba/get-pruebas y comprobamos

Para correr cualquier comando CLI definido en readme.md flask --app src.web {comando}

flask --app main.py --debug run

## Aclaracion Docker-Compose!

El docker compose fue modificado para usar la base de datos que tiene postgres + postgis (dependencia necesaria para trabajar con coordenadas)
