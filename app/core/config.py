import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
APP_ENV = os.getenv("APP_ENV", "development")

if DATABASE_URL is None:
    raise ValueError("DATABASE_URL is not set in .env file")
