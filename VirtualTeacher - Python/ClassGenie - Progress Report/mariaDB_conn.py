import mariadb
import sys

db_config = {
    'host': 'localhost',
    'port': 3307,
    'user': 'root',
    'password': 'dhanna',
    'database': 'virtual_teacher'
    }

def get_Connection():
    conn = None

    # Establish a Connection
    print("Connecting to MariaDB...")
    conn = mariadb.connect(**db_config)
    print("Connection successful!")

    return conn
