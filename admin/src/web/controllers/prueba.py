from flask import Blueprint, render_template, request
from core.models.prueba import Prueba
from core.utils.db import db
from core.services.prueba import agregar_prueba, obtener_pruebas

prueba = Blueprint("prueba", __name__, url_prefix="/prueba")


@prueba.route("/")
def home():
    return render_template("prueba.html")


@prueba.post("/new")
def save_prueba():
    name = request.form["name"]
    desc = request.form["description"]

    new_prueba = Prueba(name, description=desc)
    agregar_prueba(new_prueba)
    return "exito!"


@prueba.route("/get-pruebas")
def return_pruebas():

    pruebas = obtener_pruebas()
    return render_template("lista_pruebas.html", pruebas=pruebas)
