
from decimal import Decimal, InvalidOperation

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from app.extensions import db
from app.models.dish import Dish


dishes_bp = Blueprint(
    "dishes",
    __name__,
    url_prefix="/dishes"
)


def validate_dish_form():
    """Récupère et valide les données du formulaire."""

    name = request.form.get("name", "").strip()
    description = request.form.get("description", "").strip()
    category = request.form.get("category", "").strip()
    price_value = request.form.get("price", "").strip()

    if not name or not category or not price_value:
        flash("Veuillez remplir les champs obligatoires.", "danger")
        return None

    try:
        price = Decimal(price_value)

        if not price.is_finite() or price <= 0:
            raise InvalidOperation

    except InvalidOperation:
        flash("Veuillez saisir un prix positif et valide.", "danger")
        return None

    if len(name) > 100:
        flash("Le nom du plat ne doit pas dépasser 100 caractères.", "danger")
        return None

    if len(category) > 50:
        flash("La catégorie ne doit pas dépasser 50 caractères.", "danger")
        return None

    return {
        "name": name,
        "description": description or None,
        "category": category,
        "price": price
    }


@dishes_bp.route("/")
def index():
    dishes = Dish.query.order_by(
        Dish.created_at.desc()
    ).all()

    return render_template(
        "dishes/index.html",
        dishes=dishes
    )


@dishes_bp.route("/create", methods=["GET", "POST"])
def create():

    if request.method == "POST":

        data = validate_dish_form()

        if data is None:
            return redirect(url_for("dishes.create"))

        dish = Dish(**data)

        db.session.add(dish)
        db.session.commit()

        flash("Le plat a été ajouté avec succès.", "success")

        return redirect(url_for("dishes.index"))

    return render_template("dishes/create.html")


@dishes_bp.route("/edit/<int:dish_id>", methods=["GET", "POST"])
def edit(dish_id):

    dish = Dish.query.filter_by(
        id=dish_id
    ).first_or_404()

    if request.method == "POST":

        data = validate_dish_form()

        if data is None:
            return redirect(
                url_for("dishes.edit", dish_id=dish.id)
            )

        dish.name = data["name"]
        dish.description = data["description"]
        dish.category = data["category"]
        dish.price = data["price"]

        db.session.commit()

        flash("Le plat a été modifié avec succès.", "success")

        return redirect(url_for("dishes.index"))

    return render_template(
        "dishes/edit.html",
        dish=dish
    )


@dishes_bp.route("/delete/<int:dish_id>", methods=["POST"])
def delete(dish_id):

    dish = Dish.query.filter_by(
        id=dish_id
    ).first_or_404()

    db.session.delete(dish)
    db.session.commit()

    flash("Le plat a été supprimé avec succès.", "success")

    return redirect(url_for("dishes.index"))
