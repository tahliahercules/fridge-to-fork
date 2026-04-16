import os

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD"),  # no default for security
    "database": os.getenv("DB_NAME", "Recipe_generator")
}

SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me")
