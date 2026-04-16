import os
from pathlib import Path

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent

# Flask secret key (used for sessions / forms if needed)
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me")

# Database settings
# For now we assume a local SQLite file (simple for development).
# If your team uses MySQL instead, you can store the connection details here.
DATABASE_PATH = BASE_DIR / "recipes.db"

# Example placeholders for a MySQL-style connection (not used yet):
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "password") # <-- Change this to your MySQL root password
DB_NAME = os.getenv("DB_NAME", "Recipe_generator")