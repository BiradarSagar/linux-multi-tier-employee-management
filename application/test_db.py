from database import get_db_connection

try:
    connection = get_db_connection()

    print("Database connection successful!")

    with connection.cursor() as cursor:
        cursor.execute("SELECT VERSION() AS version")
        result = cursor.fetchone()

        print("MariaDB Version:", result["version"])

    connection.close()

except Exception as error:
    print("Database connection failed:", error)
