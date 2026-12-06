# MenuMetrics — Restaurant Food Cost & Menu Profitability Analyzer

## Project Overview

MenuMetrics is a web-based restaurant management tool designed to help independent restaurant owners and managers monitor ingredient costs, calculate menu item profitability, and make informed pricing decisions.

Restaurants frequently experience changing ingredient prices, which can affect profit margins without being immediately reflected in menu pricing. MenuMetrics addresses this problem by connecting ingredient costs to individual menu recipes and calculating food-cost percentages and gross profit.

The application also includes an AI-powered Menu Analyst that evaluates current menu and ingredient data and provides practical business recommendations.

## Features

### Dashboard
- Displays total ingredients and menu items.
- Calculates average food-cost percentage across completed recipes.
- Identifies the highest- and lowest-profit menu items.
- Displays menu profitability comparisons.
- Identifies incomplete recipes.

### Ingredient Management
- Add, edit, and delete ingredients.
- Track ingredient names, units of measurement, and unit costs.
- Maintain ingredient cost history when prices change.
- Prevent deletion of ingredients currently used in recipes.

### Menu Management
- Create, update, and delete menu items.
- Maintain menu item descriptions and selling prices.

### Recipe Management
- Associate ingredients with menu items.
- Track ingredient quantities used per recipe.
- Automatically calculate recipe costs.
- Recalculate profitability when ingredient costs or recipe quantities change.

### Profitability Analysis
- Calculate total recipe cost.
- Calculate food-cost percentage.
- Calculate gross profit.
- Calculate gross profit margin.
- Rank menu items by profitability.

### AI Menu Analyst
- Uses the OpenAI API to analyze current menu and ingredient data.
- Evaluates completed recipes and identifies major cost drivers.
- Provides practical recommendations for improving menu profitability.
- Recognizes incomplete recipes and avoids treating unknown costs as zero.
- Handles missing API credentials and external API errors.

## Technology Stack

- **Backend:** Python and Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript, and Jinja2
- **AI Integration:** OpenAI API
- **Environment Configuration:** python-dotenv
- **Markdown Rendering:** Markdown
- **HTML Sanitization:** Bleach

## Application Architecture

MenuMetrics follows a three-layer application architecture.

### Presentation Layer
HTML templates, CSS, JavaScript, and Jinja2 provide the user interface. Users interact with dashboards, forms, tables, and profitability visualizations.

### Application Layer
Flask routes handle HTTP requests and responses. Python business logic manages CRUD operations, validation, recipe calculations, and AI integration.

### Data Layer
SQLite provides persistent storage for ingredients, menu items, recipe ingredients, and ingredient cost history.

The AI Analyst retrieves current business data through the application layer and sends the relevant information to the OpenAI API for analysis.

## Database Structure

The application uses four primary SQLite tables:

| Table | Purpose |
|---|---|
| `ingredients` | Stores ingredient information and current unit costs. |
| `menu_items` | Stores menu item names, descriptions, and selling prices. |
| `recipe_ingredients` | Connects menu items to ingredients and records quantities used. |
| `ingredient_cost_history` | Records ingredient cost changes over time. |

Foreign-key relationships maintain data integrity between menu items, recipes, and ingredients.

## Installation and Setup

### Requirements
- Python
- pip
- An OpenAI API key for AI analysis

### 1. Clone the repository

```powershell
git clone https://github.com/tdbagwell/Menu-metrics.git
cd Menu-metrics
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure environment variables

Create a local `.env` file using `.env.example` as a reference.

```powershell
Copy-Item .env.example .env
```

Update `.env` with your own values:

```text
FLASK_SECRET_KEY=your_secret_key
OPENAI_API_KEY=your_openai_api_key
```

Never commit the `.env` file or expose API credentials.

### 4. Initialize the database

```powershell
python database.py
```

### 5. Start the Flask application

```powershell
python app.py
```

Open the application in a browser:

http://127.0.0.1:5521/

## Food-Cost Guidelines

MenuMetrics uses the following food-cost classifications:

| Food-Cost Percentage | Classification |
|---|---|
| Below 25% | Excellent |
| 25%–35% | Good |
| Above 35% | Needs Attention |

These classifications are application guidelines intended to help users evaluate menu performance.

## Security and Validation

- Environment variables protect application secrets and API credentials.
- `.env`, local databases, and Python cache files are excluded through `.gitignore`.
- Server-side validation protects business operations.
- SQLite foreign-key constraints help maintain relational integrity.
- AI-generated Markdown is sanitized with Bleach before being rendered as HTML.
- External API errors are handled without exposing technical details to end users.

## Project Purpose

MenuMetrics demonstrates the integration of database management, Python business logic, web development, data visualization, and artificial intelligence into a practical business application.

Its goal is to help independent restaurant operators better understand their food costs, protect profit margins, and make data-informed menu decisions.