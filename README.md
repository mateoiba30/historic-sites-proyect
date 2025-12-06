# Starting the repo

1. start the Docker engine (open Docker Desktop)
2. in a terminal:
   run `docker compose up`
3. in another terminal:
   `source .venv/bin/activate`
   `poetry install` → only the first time or when dependencies change
   `flask --app main.py --debug run`

   if it doesn’t work, try:
   `poetry run flask --app main.py --debug run --host=0.0.0.0 --port=5000`
4. in a third terminal:

   go to `cd /home/mate/Documents/1 uni/2025/cuatri2/proyecto/pra/portal`

   run `npm run dev`
5. in another terminal insert data (optional):
   `source .venv/bin/activate`
   `flask --app src.web db-reset`
   `flask --app src.web db-seed`

If it doesn’t work you may need to remove Docker volumes:

`docker compose down -v`

and instead of running `docker compose up`, do:

`docker compose up --build`

# Ports

* port 5000 → web page
* port 8080 → pgAdmin
* port 5173 → public app

# Brief FS overview

`web/template/pages/` → the frontend pages visible to users; they connect to endpoints and often reference other HTML files in `web/template` and forms in `web/forms`.

The rest of `web/template/` contains additional useful frontend components.

`web/forms` → validates form data submitted from the frontend.

`web/controller` → well-modularized endpoints; they usually call backend functions in `core/service`.

`core/services` → backend functionality that can interact directly with the DB. May refer to additional logic in `core/utils`.

`core/models` → validates information received by the backend; runs automatically.

`core/utils` → additional backend functionality.

# FS

* **src**: the central part of the application

  * **cli**: command-line interface. These are commands to interact from the terminal. Allows running:
    `flask --app src.web db-reset`
    `flask --app src.web db-seed`
  * **core**: main backend logic with direct DB queries; independent from the web interface

    * **factories**: generates random data for testing

    * **models**: one file per database table. Each file defines a class with the table’s fields to simplify DB manipulation. For each attribute, several things are defined:

      ```jsx
      name: Mapped[str] = mapped_column(db.String(128), nullable=False, unique=True, default="Sin nombre")
      #  ↑      ↑                        ↑              ↑              ↑         ↑
      # Name   PythonType              SQLType     Restriction   Restriction   Default
      ```

    * **seeders**: loads required fixed data; only called from cli

    * **services**: functionality (which may interact directly with the db) tied to a specific section of the application, such as CRUD operations, business logic (e.g., email must be unique), domain validations (e.g., email must match the key), etc.

    * **utils**: miscellaneous functions, such as deleting DB data
  * **web**: backend exposure plus some frontend; no direct DB queries; dependent on the web interface

    * **controllers**: modular endpoints separated into different files and loaded together in `__init__.py`. Each file has a blueprint (a group of endpoints) for organization.
    * **forms**: one file per controller endpoint. Each file defines a class specifying the data types received by the endpoint and includes an automatic validation method.
    * **handlers**: in `__init__.py` registers functions that handle custom errors declared in `http_errors.py`. The file `auth.py` defines login decorators, so any endpoint with `@login_required` must run this function.
    * **templates**: frontend HTML

      * **components**: reusable components like pagination
      * **features**: more specific grouped components depending on who uses them
      * **layouts**: base frontend style imported everywhere
      * **pages**: frontend pages for different links. Each has the following subpages, shown depending on the button pressed:

        * `create.html.jinja`: page to create information
        * `edit.html.jinja`: page to edit information
        * `index.html.jinja`: page to show information
        * `show.html.jinja`: page to view a single item
      * `http_error.html`

# Layered Architecture

```jsx
Controllers (web) ──> Services ──> Models ──> Database
                        ↑
                   Business logic
                   Validations
                   Transactions
                   Domain rules
```
