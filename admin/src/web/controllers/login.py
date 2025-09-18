from flask import Blueprint, render_template, request, redirect, url_for, flash

login_bp = Blueprint("login", __name__, url_prefix="/login")


@login_bp.route("/")
def login_page():
    return render_template("login/login.html")