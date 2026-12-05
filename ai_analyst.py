import os
from openai import OpenAI
from business import get_menu_profitability, get_ingredients
import json
from business import (
    get_menu_profitability,
    get_ingredients,
    get_recipe_ingredients
)


# Keep the model name in one place so it can be changed easily.
AI_MODEL = "gpt-5.4-nano"


def generate_menu_analysis():
    """
    Generate AI-powered menu profitability recommendations
    using current MenuMetrics database information.
    """

    api_key = os.getenv("OPENAI_API_KEY")

    #THIS IS FOR TESTING PURPOSES
    #api_key = None

    if not api_key:
        raise ValueError(
            "OpenAI API key is missing. Check your .env configuration."
        )

    # Retrieve current business data from SQLite through business.py.
    profitability = get_menu_profitability()
    ingredients = get_ingredients()

    if not profitability:
        raise ValueError(
            "Add at least one menu item before requesting an AI analysis."
        )

    # Prepare a concise summary of menu items.
    # Prepare detailed menu item and recipe information.
    menu_data = []

    for item in profitability:

        # Retrieve the actual ingredients and quantities for this recipe.
        recipe = get_recipe_ingredients(item["menu_item_id"])

        # An incomplete recipe must not be treated as having zero food cost.
        is_complete = len(recipe) > 0

        recipe_details = [
            {
                "ingredient": ingredient["ingredient_name"],
                "quantity_used": ingredient["quantity_used"],
                "unit": ingredient["unit_of_measure"],
                "unit_cost": ingredient["unit_cost"],
                "total_ingredient_cost": ingredient["ingredient_total_cost"]
            }
            for ingredient in recipe
        ]

        menu_data.append({
            "name": item["name"],
            "selling_price": item["selling_price"],
            "recipe_cost": (
                item["total_recipe_cost"] if is_complete else None
            ),
            "food_cost_percentage": (
                item["food_cost_percentage"] if is_complete else None
            ),
            "gross_profit": (
                item["gross_profit"] if is_complete else None
            ),
            "gross_profit_margin": (
                item["gross_profit_margin"] if is_complete else None
            ),
            "recipe_status": (
                "Complete" if is_complete else "Incomplete"
            ),
            "ingredients": recipe_details
        })

    # Prepare current ingredient costs.
    ingredient_data = [
        {
            "name": ingredient["name"],
            "unit": ingredient["unit_of_measure"],
            "unit_cost": ingredient["unit_cost"]
        }
        for ingredient in ingredients
    ]

    business_data = {
        "menu_items": menu_data,
        "ingredients": ingredient_data
    }

    client = OpenAI(api_key=api_key)

    response = client.responses.create(
        model=AI_MODEL,
        instructions=(
            "You are a restaurant menu profitability consultant. "
            "Analyze the supplied MenuMetrics business data and provide "
            "practical recommendations for an independent restaurant owner. "

            "Use the actual ingredient quantities and costs provided to "
            "identify specific cost drivers. Calculate ingredient costs "
            "only from the supplied quantities and unit costs. "

            "Identify strong and weak performers using completed recipes. "
            "Never treat an incomplete recipe as having zero food cost or "
            "zero actual ingredient expense. Its profitability is unknown. "

            "Do not invent sales volume, customer demand, supplier prices, "
            "ingredient quantities, or other missing information. "

            "Use the following food-cost guidelines as MenuMetrics "
            "application classifications: below 25% is Excellent, "
            "25% through 35% is Good, and above 35% Needs Attention. "
            "These are guidelines, not universal restaurant-industry rules. "

            "Organize your response using standard Markdown headings, "
            "bold text, and bullet points. Do not escape Markdown "
            "characters with backslashes. "

            "Provide an executive summary, item-by-item analysis, "
            "ingredient-level cost observations, and prioritized "
            "recommendations."
        ),
        input=(
            "Analyze the following current restaurant menu and ingredient "
            "data. Provide practical recommendations based only on the "
            "information supplied.\n\n"
            f"{json.dumps(business_data, indent=2)}"
        )
    )

    return response.output_text