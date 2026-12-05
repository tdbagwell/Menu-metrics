from flask import Flask, render_template, request, redirect, url_for, flash
from config import Config
from database import initialize_database
from business import (
    add_ingredient,
    get_ingredients,
    update_ingredient,
    delete_ingredient,
    add_menu_item,
    get_menu_items,
    update_menu_item,
    delete_menu_item,
    add_recipe_ingredient,
    get_recipe_ingredients,
    calculate_menu_item_metrics,
    update_recipe_ingredient,
    delete_recipe_ingredient,
    get_menu_profitability
)
from ai_analyst import generate_menu_analysis
import markdown
import bleach

app = Flask(__name__)
app.config.from_object(Config)

# Initialize the SQLite database
initialize_database()

@app.route("/")
def home():
    ingredients = get_ingredients()
    menu_items = get_menu_items()
    profitability = get_menu_profitability()

    # Only include menu items with ingredients and a valid food cost percentage.
    completed_recipes = [
        item for item in profitability
        if item["ingredient_count"] > 0
        and item["food_cost_percentage"] is not None
    ]

    # Calculate average food cost percentage.
    if completed_recipes:
        average_food_cost = sum(
            item["food_cost_percentage"]
            for item in completed_recipes
        ) / len(completed_recipes)
    else:
        average_food_cost = None

    # Identify the most and least profitable completed recipes.
    highest_profit = max(
        completed_recipes,
        key=lambda item: item["gross_profit"],
        default=None
    )

    lowest_profit = min(
        completed_recipes,
        key=lambda item: item["gross_profit"],
        default=None
    )

    return render_template(
        "dashboard.html",
        total_ingredients=len(ingredients),
        total_menu_items=len(menu_items),
        average_food_cost=average_food_cost,
        highest_profit=highest_profit,
        lowest_profit=lowest_profit,
        profitability=profitability
    )

@app.route("/ingredients")
def ingredients():
    ingredient_list = get_ingredients()

    return render_template(
        "ingredients.html",
        ingredients=ingredient_list
    )

@app.route("/ingredients/add", methods=["POST"])
def add_ingredient_route():
    name = request.form.get("name", "")
    unit_of_measure = request.form.get("unit_of_measure", "")
    unit_cost = request.form.get("unit_cost", "")
    supplier = request.form.get("supplier", "")

    try:
        add_ingredient(
            name,
            unit_of_measure,
            unit_cost,
            supplier
        )

        flash("Ingredient added successfully!", "success")

    except ValueError as error:
        flash(str(error), "error")

    return redirect(url_for("ingredients"))

@app.route("/ingredients/<int:ingredient_id>/update", methods=["POST"])
def update_ingredient_route(ingredient_id):
    name = request.form.get("name", "")
    unit_of_measure = request.form.get("unit_of_measure", "")
    unit_cost = request.form.get("unit_cost", "")
    supplier = request.form.get("supplier", "")

    try:
        update_ingredient(
            ingredient_id,
            name,
            unit_of_measure,
            unit_cost,
            supplier
        )

        flash("Ingredient updated successfully!", "success")

    except ValueError as error:
        flash(str(error), "error")

    return redirect(url_for("ingredients"))

@app.route("/ingredients/<int:ingredient_id>/delete", methods=["POST"])
def delete_ingredient_route(ingredient_id):
    try:
        delete_ingredient(ingredient_id)

        flash("Ingredient deleted successfully!", "success")

    except ValueError as error:
        flash(str(error), "error")

    return redirect(url_for("ingredients"))

@app.route("/menu")
def menu():
    menu_items = get_menu_items()

    return render_template(
        "menu.html",
        menu_items=menu_items
    )

@app.route("/menu/add", methods=["POST"])
def add_menu_item_route():
    name = request.form.get("name", "")
    selling_price = request.form.get("selling_price", "")
    description = request.form.get("description", "")

    try:
        add_menu_item(
            name,
            selling_price,
            description
        )

        flash("Menu item added successfully!", "success")

    except ValueError as error:
        flash(str(error), "error")

    return redirect(url_for("menu"))

@app.route("/menu/<int:menu_item_id>/update", methods=["POST"])
def update_menu_item_route(menu_item_id):
    name = request.form.get("name", "")
    selling_price = request.form.get("selling_price", "")
    description = request.form.get("description", "")

    try:
        update_menu_item(
            menu_item_id,
            name,
            selling_price,
            description
        )

        flash("Menu item updated successfully!", "success")

    except ValueError as error:
        flash(str(error), "error")

    return redirect(url_for("menu"))

@app.route("/menu/<int:menu_item_id>/delete", methods=["POST"])
def delete_menu_item_route(menu_item_id):
    try:
        delete_menu_item(menu_item_id)

        flash("Menu item deleted successfully!", "success")

    except ValueError as error:
        flash(str(error), "error")

    return redirect(url_for("menu"))

@app.route("/healthcheck")
def healthcheck():
    return {
        "status": "success",
        "message": "MenuMetrics application is running."
    }


@app.route("/recipes")
def recipes():
    menu_items = get_menu_items()
    ingredients = get_ingredients()

    # Select the menu item specified in the URL.
    selected_id = request.args.get("menu_item_id", type=int)

    # Default to the first menu item.
    if selected_id is None and menu_items:
        selected_id = menu_items[0]["menu_item_id"]

    selected_item = next(
        (
            item for item in menu_items
            if item["menu_item_id"] == selected_id
        ),
        None
    )

    recipe_ingredients = []
    metrics = None

    if selected_item:
        recipe_ingredients = get_recipe_ingredients(selected_id)
        metrics = calculate_menu_item_metrics(selected_id)

    return render_template(
        "recipes.html",
        menu_items=menu_items,
        ingredients=ingredients,
        selected_item=selected_item,
        recipe_ingredients=recipe_ingredients,
        metrics=metrics
    )


@app.route("/recipes/add", methods=["POST"])
def add_recipe_ingredient_route():
    menu_item_id = request.form.get("menu_item_id", type=int)
    ingredient_id = request.form.get("ingredient_id", type=int)
    quantity_used = request.form.get("quantity_used", "")

    try:
        add_recipe_ingredient(
            menu_item_id,
            ingredient_id,
            quantity_used
        )

        flash("Ingredient added to recipe successfully!", "success")

    except ValueError as error:
        flash(str(error), "error")

    return redirect(
        url_for("recipes", menu_item_id=menu_item_id)
    )

@app.route("/recipes/update", methods=["POST"])
def update_recipe_ingredient_route():
    menu_item_id = request.form.get("menu_item_id", type=int)
    ingredient_id = request.form.get("ingredient_id", type=int)
    quantity_used = request.form.get("quantity_used", "")

    try:
        update_recipe_ingredient(
            menu_item_id,
            ingredient_id,
            quantity_used
        )

        flash("Recipe ingredient updated successfully!", "success")

    except ValueError as error:
        flash(str(error), "error")

    return redirect(
        url_for("recipes", menu_item_id=menu_item_id)
    )

@app.route("/recipes/delete", methods=["POST"])
def delete_recipe_ingredient_route():
    menu_item_id = request.form.get("menu_item_id", type=int)
    ingredient_id = request.form.get("ingredient_id", type=int)

    try:
        delete_recipe_ingredient(
            menu_item_id,
            ingredient_id
        )

        flash("Ingredient removed from recipe successfully!", "success")

    except ValueError as error:
        flash(str(error), "error")

    return redirect(
        url_for("recipes", menu_item_id=menu_item_id)
    )

@app.route("/ai-analyst", methods=["GET", "POST"])
def ai_analyst():
    analysis = None

    if request.method == "POST":
        try:
            analysis = generate_menu_analysis()

        except ValueError as error:
            flash(str(error), "error")

        except Exception:
            app.logger.exception("AI Menu Analyst request failed.")
            flash(
                "The AI analysis could not be completed. "
                "Check your API configuration and try again.",
                "error"
            )

    formatted_analysis = None

    if analysis:
        html_analysis = markdown.markdown(
            analysis,
            extensions=["extra", "nl2br"]
        )

        allowed_tags = [
            "p", "br", "strong", "em",
            "ul", "ol", "li",
            "h2", "h3", "h4",
            "blockquote", "code", "pre", "hr"
        ]

        formatted_analysis = bleach.clean(
            html_analysis,
            tags=allowed_tags,
            attributes={},
            strip=True
        )

    return render_template(
        "ai_analyst.html",
        analysis=formatted_analysis
    )

if __name__ == "__main__":
    app.run(debug=True, port=5521)