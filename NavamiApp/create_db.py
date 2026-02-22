import MySQLdb
import sys

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'passwd': 'Neelambari10',
}

def create_database():
    try:
        conn = MySQLdb.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS studentnav_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
        print("Database 'studentnav_db' checked/created successfully.")
        cursor.close()
        conn.close()
    except MySQLdb.Error as e:
        print(f"Error creating database: {e}")
        sys.exit(1)

if __name__ == "__main__":
    create_database()
