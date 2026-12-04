import sqlite3
from pathlib import Path

# Store the database in the main project folder.
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "menu_metrics.db"


def get_connection():
    """Create and return a connection to the SQLite database."""
    connection = sqlite3.connect(DATABASE_PATH)

    # Allow rows to be accessed by column name.
    connection.row_factory = sqlite3.Row

    # Enforce foreign key relationships.
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """Create all database tables if they do not already exist."""

    connection = get_connection()

    try:
        connection.executescript("""

            CREATE TABLE IF NOT EXISTS ingredients (
                ingredient_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL COLLATE NOCASE UNIQUE,
                unit_of_measure TEXT NOT NULL,
                unit_cost REAL NOT NULL CHECK (unit_cost >= 0),
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS menu_items (
                menu_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL COLLATE NOCASE UNIQUE,
                selling_price REAL NOT NULL CHECK (selling_price >= 0),
                description TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS recipe_ingredients (
                menu_item_id INTEGER NOT NULL,
                ingredient_id INTEGER NOT NULL,
                quantity_used REAL NOT NULL CHECK (quantity_used > 0),

                PRIMARY KEY (menu_item_id, ingredient_id),

                FOREIGN KEY (menu_item_id)
                    REFERENCES menu_items(menu_item_id)
                    ON DELETE CASCADE,

                FOREIGN KEY (ingredient_id)
                    REFERENCES ingredients(ingredient_id)
                    ON DELETE RESTRICT
            );

            CREATE TABLE IF NOT EXISTS ingredient_cost_history (
                history_id INTEGER PRIMARY KEY AUTOINCREMENT,
                ingredient_id INTEGER NOT NULL,
                unit_cost REAL NOT NULL CHECK (unit_cost >= 0),
                effective_date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                supplier TEXT,

                FOREIGN KEY (ingredient_id)
                    REFERENCES ingredients(ingredient_id)
                    ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_recipe_ingredient
                ON recipe_ingredients(ingredient_id);

            CREATE INDEX IF NOT EXISTS idx_cost_history_ingredient
                ON ingredient_cost_history(ingredient_id);

        """)

        connection.commit()

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
    print("MenuMetrics database initialized successfully.")