#This is a testing environment for my business logic and is not intended for use in the final build of the project
from business import (
    get_ingredients,
    get_menu_items,
    add_recipe_ingredient,
    get_recipe_ingredients,
    update_recipe_ingredient,
    delete_recipe_ingredient
)

print("\n--- Finding Test Menu Item ---")

menu_items = get_menu_items()
ingredients = get_ingredients()

pizza = next(
    item for item in menu_items
    if item["name"] == "Classic Cheese Pizza"
)

cheese = next(
    item for item in ingredients
    if item["name"] == "Mozzarella Cheese"
)

dough = next(
    item for item in ingredients
    if item["name"] == "Pizza Dough"
)

sauce = next(
    item for item in ingredients
    if item["name"] == "Tomato Sauce"
)

print("Testing recipe for:", pizza["name"])

print("\n--- Adding Recipe Ingredients ---")

add_recipe_ingredient(
    pizza["menu_item_id"], cheese["ingredient_id"], 4
)

add_recipe_ingredient(
    pizza["menu_item_id"], dough["ingredient_id"], 8
)

add_recipe_ingredient(
    pizza["menu_item_id"], sauce["ingredient_id"], 3
)

print("\n--- Current Recipe ---")

for item in get_recipe_ingredients(pizza["menu_item_id"]):
    print(
        item["ingredient_name"],
        "- Quantity:", item["quantity_used"],
        item["unit_of_measure"],
        "- Cost: $", round(item["ingredient_total_cost"], 2)
    )

print("\n--- Updating Cheese Quantity ---")

update_recipe_ingredient(
    pizza["menu_item_id"],
    cheese["ingredient_id"],
    5
)

print("\n--- Updated Recipe ---")

for item in get_recipe_ingredients(pizza["menu_item_id"]):
    print(
        item["ingredient_name"],
        "- Quantity:", item["quantity_used"],
        item["unit_of_measure"],
        "- Cost: $", round(item["ingredient_total_cost"], 2)
    )

print("\n--- Testing Ingredient Removal ---")

delete_recipe_ingredient(
    pizza["menu_item_id"],
    sauce["ingredient_id"]
)

print("Remaining recipe ingredients:")

for item in get_recipe_ingredients(pizza["menu_item_id"]):
    print(item["ingredient_name"], "-", item["quantity_used"])

print("\nRecipe tests completed.")