
from flask import Blueprint, render_template, jsonify

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return render_template("dashboard.html")


@main_bp.route("/login")
def login():
    return render_template("login.html")


@main_bp.route("/dishes")
def dishes():
    # Pour le moment, la base de données n'est pas encore disponible
    all_dishes = []

    return render_template(
        "dishes/index.html",
        dishes=all_dishes
    )


@main_bp.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "RestoManager"
    }), 200
