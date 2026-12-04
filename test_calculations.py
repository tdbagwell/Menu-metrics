#This is a testing environment for my business logic and is not intended for use in the final build of the project
from business import (
    get_menu_items,
    calculate_menu_item_metrics,
    get_menu_profitability
)

print("\n--- Testing Individual Menu Item Calculations ---")

menu_items = get_menu_items()

pizza = next(
    item for item in menu_items
    if item["name"] == "Classic Cheese Pizza"
)

metrics = calculate_menu_item_metrics(
    pizza["menu_item_id"]
)

print("\nMenu Item:", metrics["name"])
print("Selling Price: $", metrics["selling_price"])
print("Total Recipe Cost: $", metrics["total_recipe_cost"])
print("Food Cost Percentage:", metrics["food_cost_percentage"], "%")
print("Gross Profit: $", metrics["gross_profit"])
print("Gross Profit Margin:", metrics["gross_profit_margin"], "%")
print("Number of Ingredients:", metrics["ingredient_count"])

print("\n--- Testing Menu Profitability Ranking ---")

for item in get_menu_profitability():
    print(
        item["name"],
        "| Gross Profit: $", item["gross_profit"],
        "| Food Cost:", item["food_cost_percentage"], "%"
    )

print("\nFood cost calculation tests completed.")