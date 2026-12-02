
import os
from pathlib import Path

import pymysql
from dotenv import load_dotenv

# Load environment variables from the .env file
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)


def get_db_connection():
    """Create and return a MariaDB database connection."""

    connection = pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        cursorclass=pymysql.cursors.DictCursor
    )

    return connection

