import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

load_dotenv(os.path.join(BASE_DIR, ".env"))

class Config:
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY")
    DATABASE_PATH = os.path.join(BASE_DIR, "menu_metrics.db")
