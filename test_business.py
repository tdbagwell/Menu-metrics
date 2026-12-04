#This is a testing environment for my business logic and is not intended for use in the final build of the project
from business import (
    add_ingredient,
    get_ingredients,
    update_ingredient
)

print("\n--- Adding Test Ingredients ---")

add_ingredient("Mozzarella Cheese", "oz", 0.25, "Test Supplier")
add_ingredient("Pizza Dough", "oz", 0.08, "Test Supplier")
add_ingredient("Tomato Sauce", "oz", 0.12, "Test Supplier")

print("\n--- Current Ingredients ---")

for ingredient in get_ingredients():
    print(
        ingredient["name"],
        "-",
        ingredient["unit_of_measure"],
        "- $",
        ingredient["unit_cost"]
    )

print("\n--- Updating Ingredient Cost ---")

ingredients = get_ingredients()

cheese = next(
    item for item in ingredients
    if item["name"] == "Mozzarella Cheese"
)

update_ingredient(
    cheese["ingredient_id"],
    "Mozzarella Cheese",
    "oz",
    0.30,
    "Updated Test Supplier"
)

print("\n--- Updated Ingredients ---")

for ingredient in get_ingredients():
    print(
        ingredient["name"],
        "- $",
        ingredient["unit_cost"]
    )

print("\nIngredient tests completed.")