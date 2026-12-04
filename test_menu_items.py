#This is a testing environment for my business logic and is not intended for use in the final build of the project
from business import add_menu_item, get_menu_items, update_menu_item

print("\n--- Adding Test Menu Items ---")

add_menu_item(
    "Classic Cheese Pizza",
    14.99,
    "Traditional cheese pizza"
)

add_menu_item(
    "Margherita Pizza",
    16.99,
    "Tomato, mozzarella, and fresh basil"
)

print("\n--- Current Menu Items ---")

for item in get_menu_items():
    print(
        item["name"],
        "- $", item["selling_price"],
        "-", item["description"]
    )

print("\n--- Updating Menu Item ---")

menu_items = get_menu_items()

cheese_pizza = next(
    item for item in menu_items
    if item["name"] == "Classic Cheese Pizza"
)

update_menu_item(
    cheese_pizza["menu_item_id"],
    "Classic Cheese Pizza",
    15.99,
    "Traditional cheese pizza with mozzarella"
)

print("\n--- Updated Menu Items ---")

for item in get_menu_items():
    print(item["name"], "- $", item["selling_price"])

print("\nMenu item tests completed.")