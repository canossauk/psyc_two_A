# 
#  Import LIBRARIES
import psycopg
from contextlib import contextmanager

#  Import FILES
from config import db_settings
#  ______________________
# 


def get_connection_info() -> dict:
    """Return connection parameters as a dictionary based on settings."""
    return {
        "host": db_settings.db_host,
        "port": db_settings.db_port,
        "user": db_settings.db_user,
        "password": db_settings.db_password,
        "dbname": db_settings.db_name,
    }

@contextmanager
def get_db_connection():
    """
    Context manager for database connections using Psycopg 3.
    
    This yields a connection that will automatically commit transactions 
    if no exceptions are raised, and rollback if an error occurs. 
    The connection is automatically closed when the context exits.
    
    Usage:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM items")
                params = cur.fetchall()
    """
    # Connect using unpacked keyword arguments
    # Psycopg 3 uses 'autocommit=False' by default, and its context manager 
    # handles the transaction lifecycle block automatically.
    with psycopg.connect(**get_connection_info()) as conn:
        yield conn

