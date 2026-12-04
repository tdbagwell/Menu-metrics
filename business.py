import sqlite3
from database import get_connection


def add_ingredient(name, unit_of_measure, unit_cost, supplier=None):
    """Add a new ingredient and record its initial cost."""

    name = name.strip() if isinstance(name, str) else ""
    unit_of_measure = (
        unit_of_measure.strip()
        if isinstance(unit_of_measure, str)
        else ""
    )

    if not name:
        raise ValueError("Ingredient name is required.")

    if not unit_of_measure:
        raise ValueError("Unit of measure is required.")

    try:
        unit_cost = float(unit_cost)
    except (TypeError, ValueError):
        raise ValueError("Unit cost must be a valid number.")

    if unit_cost < 0:
        raise ValueError("Unit cost cannot be negative.")

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO ingredients
                (name, unit_of_measure, unit_cost)
            VALUES (?, ?, ?)
            """,
            (name, unit_of_measure, unit_cost)
        )

        ingredient_id = cursor.lastrowid

        connection.execute(
            """
            INSERT INTO ingredient_cost_history
                (ingredient_id, unit_cost, supplier)
            VALUES (?, ?, ?)
            """,
            (ingredient_id, unit_cost, supplier)
        )

        connection.commit()

        return ingredient_id

    except sqlite3.IntegrityError:
        connection.rollback()
        raise ValueError(
            "An ingredient with that name already exists."
        )

    finally:
        connection.close()


def get_ingredients():
    """Retrieve all ingredients."""

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            SELECT *
            FROM ingredients
            ORDER BY name
            """
        )

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def update_ingredient(
    ingredient_id,
    name,
    unit_of_measure,
    unit_cost,
    supplier=None
):
    """Update an ingredient and record cost changes."""

    name = name.strip() if isinstance(name, str) else ""
    unit_of_measure = (
        unit_of_measure.strip()
        if isinstance(unit_of_measure, str)
        else ""
    )

    if not name:
        raise ValueError("Ingredient name is required.")

    if not unit_of_measure:
        raise ValueError("Unit of measure is required.")

    try:
        unit_cost = float(unit_cost)
    except (TypeError, ValueError):
        raise ValueError("Unit cost must be a valid number.")

    if unit_cost < 0:
        raise ValueError("Unit cost cannot be negative.")

    connection = get_connection()

    try:
        existing = connection.execute(
            """
            SELECT unit_cost
            FROM ingredients
            WHERE ingredient_id = ?
            """,
            (ingredient_id,)
        ).fetchone()

        if existing is None:
            raise ValueError("Ingredient was not found.")

        connection.execute(
            """
            UPDATE ingredients
            SET name = ?,
                unit_of_measure = ?,
                unit_cost = ?
            WHERE ingredient_id = ?
            """,
            (name, unit_of_measure, unit_cost, ingredient_id)
        )

        # Record a history entry only when the cost changes.
        if existing["unit_cost"] != unit_cost:
            connection.execute(
                """
                INSERT INTO ingredient_cost_history
                    (ingredient_id, unit_cost, supplier)
                VALUES (?, ?, ?)
                """,
                (ingredient_id, unit_cost, supplier)
            )

        connection.commit()

    except sqlite3.IntegrityError:
        connection.rollback()
        raise ValueError(
            "Another ingredient already uses that name."
        )

    finally:
        connection.close()


def delete_ingredient(ingredient_id):
    """Delete an ingredient if it is not used in a recipe."""

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            DELETE FROM ingredients
            WHERE ingredient_id = ?
            """,
            (ingredient_id,)
        )

        if cursor.rowcount == 0:
            raise ValueError("Ingredient was not found.")

        connection.commit()

    except sqlite3.IntegrityError:
        connection.rollback()
        raise ValueError(
            "This ingredient is currently used in a recipe "
            "and cannot be deleted."
        )

    finally:
        connection.close()

def add_menu_item(name, selling_price, description=None):
    """Add a new menu item to the database."""
    name = name.strip()
    description = description.strip() if description else None

    if not name:
        raise ValueError("Menu item name is required.")

    try:
        selling_price = float(selling_price)
    except (TypeError, ValueError):
        raise ValueError("Selling price must be a valid number.")

    if selling_price < 0:
        raise ValueError("Selling price cannot be negative.")

    connection = get_connection()
    try:
        cursor = connection.execute(
            """
            INSERT INTO menu_items (name, selling_price, description)
            VALUES (?, ?, ?)
            """,
            (name, selling_price, description)
        )
        connection.commit()
        return cursor.lastrowid

    except sqlite3.IntegrityError:
        connection.rollback()
        raise ValueError("A menu item with that name already exists.")

    finally:
        connection.close()

def get_menu_items():
    """Return all menu items."""
    connection = get_connection()
    try:
        rows = connection.execute(
            """
            SELECT menu_item_id, name, selling_price, description, created_at
            FROM menu_items
            ORDER BY name
            """
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        connection.close()


def update_menu_item(menu_item_id, name, selling_price, description=None):
    """Update an existing menu item."""
    name = name.strip()
    description = description.strip() if description else None

    if not name:
        raise ValueError("Menu item name is required.")

    try:
        selling_price = float(selling_price)
    except (TypeError, ValueError):
        raise ValueError("Selling price must be a valid number.")

    if selling_price < 0:
        raise ValueError("Selling price cannot be negative.")

    connection = get_connection()
    try:
        existing = connection.execute(
            "SELECT menu_item_id FROM menu_items WHERE menu_item_id = ?",
            (menu_item_id,)
        ).fetchone()

        if existing is None:
            raise ValueError("Menu item was not found.")

        connection.execute(
            """
            UPDATE menu_items
            SET name = ?, selling_price = ?, description = ?
            WHERE menu_item_id = ?
            """,
            (name, selling_price, description, menu_item_id)
        )

        connection.commit()

    except sqlite3.IntegrityError:
        connection.rollback()
        raise ValueError("A menu item with that name already exists.")

    finally:
        connection.close()


def delete_menu_item(menu_item_id):
    """Delete a menu item from the database."""
    connection = get_connection()
    try:
        cursor = connection.execute(
            "DELETE FROM menu_items WHERE menu_item_id = ?",
            (menu_item_id,)
        )

        if cursor.rowcount == 0:
            raise ValueError("Menu item was not found.")

        connection.commit()

    finally:
        connection.close()

def add_recipe_ingredient(menu_item_id, ingredient_id, quantity_used):
    """Add an ingredient and its quantity to a menu item's recipe."""

    try:
        quantity_used = float(quantity_used)
    except (TypeError, ValueError):
        raise ValueError("Quantity must be a valid number.")

    if quantity_used <= 0:
        raise ValueError("Quantity must be greater than zero.")

    connection = get_connection()
    try:
        connection.execute(
            """
            INSERT INTO recipe_ingredients
                (menu_item_id, ingredient_id, quantity_used)
            VALUES (?, ?, ?)
            """,
            (menu_item_id, ingredient_id, quantity_used)
        )
        connection.commit()

    except sqlite3.IntegrityError as error:
        connection.rollback()
        raise ValueError(
            "Could not add this ingredient. Check that the menu item "
            "and ingredient exist and that this ingredient is not "
            "already in the recipe."
        ) from error

    finally:
        connection.close()


def get_recipe_ingredients(menu_item_id):
    """Retrieve all ingredients associated with a menu item."""

    connection = get_connection()
    try:
        rows = connection.execute(
            """
            SELECT
                ri.menu_item_id,
                ri.ingredient_id,
                i.name AS ingredient_name,
                ri.quantity_used,
                i.unit_of_measure,
                i.unit_cost,
                (ri.quantity_used * i.unit_cost) AS ingredient_total_cost
            FROM recipe_ingredients AS ri
            JOIN ingredients AS i
                ON ri.ingredient_id = i.ingredient_id
            WHERE ri.menu_item_id = ?
            ORDER BY i.name
            """,
            (menu_item_id,)
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        connection.close()

def update_recipe_ingredient(menu_item_id, ingredient_id, quantity_used):
    """Update the quantity of an ingredient in a menu item's recipe."""

    try:
        quantity_used = float(quantity_used)
    except (TypeError, ValueError):
        raise ValueError("Quantity must be a valid number.")

    if quantity_used <= 0:
        raise ValueError("Quantity must be greater than zero.")

    connection = get_connection()
    try:
        cursor = connection.execute(
            """
            UPDATE recipe_ingredients
            SET quantity_used = ?
            WHERE menu_item_id = ? AND ingredient_id = ?
            """,
            (quantity_used, menu_item_id, ingredient_id)
        )

        if cursor.rowcount == 0:
            raise ValueError("Recipe ingredient was not found.")

        connection.commit()

    finally:
        connection.close()

def delete_recipe_ingredient(menu_item_id, ingredient_id):
    """Remove an ingredient from a menu item's recipe."""

    connection = get_connection()
    try:
        cursor = connection.execute(
            """
            DELETE FROM recipe_ingredients
            WHERE menu_item_id = ? AND ingredient_id = ?
            """,
            (menu_item_id, ingredient_id)
        )

        if cursor.rowcount == 0:
            raise ValueError("Recipe ingredient was not found.")

        connection.commit()

    finally:
        connection.close()

def calculate_menu_item_metrics(menu_item_id):
    """
    Calculate food cost and profitability metrics
    for one menu item.
    """

    connection = get_connection()
    try:
        menu_item = connection.execute(
            """
            SELECT menu_item_id, name, selling_price
            FROM menu_items
            WHERE menu_item_id = ?
            """,
            (menu_item_id,)
        ).fetchone()

        if menu_item is None:
            raise ValueError("Menu item was not found.")

        menu_item = dict(menu_item)

    finally:
        connection.close()

    recipe = get_recipe_ingredients(menu_item_id)

    total_recipe_cost = sum(
        ingredient["ingredient_total_cost"]
        for ingredient in recipe
    )

    selling_price = menu_item["selling_price"]
    gross_profit = selling_price - total_recipe_cost

    if selling_price > 0:
        food_cost_percentage = (
            total_recipe_cost / selling_price
        ) * 100

        gross_profit_margin = (
            gross_profit / selling_price
        ) * 100
    else:
        food_cost_percentage = None
        gross_profit_margin = None

    return {
        "menu_item_id": menu_item["menu_item_id"],
        "name": menu_item["name"],
        "selling_price": selling_price,
        "total_recipe_cost": round(total_recipe_cost, 2),
        "food_cost_percentage": (
            round(food_cost_percentage, 2)
            if food_cost_percentage is not None else None
        ),
        "gross_profit": round(gross_profit, 2),
        "gross_profit_margin": (
            round(gross_profit_margin, 2)
            if gross_profit_margin is not None else None
        ),
        "ingredient_count": len(recipe)
    }


def get_menu_profitability():
    """
    Calculate profitability metrics for every menu item.
    Sort menu items from highest to lowest gross profit.
    """

    menu_items = get_menu_items()

    results = [
        calculate_menu_item_metrics(item["menu_item_id"])
        for item in menu_items
    ]

    return sorted(
        results,
        key=lambda item: item["gross_profit"],
        reverse=True
    )