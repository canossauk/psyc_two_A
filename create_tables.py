# 
#  Import LIBRARIES
from database import get_db_connection
#  Import FILES
#  ______________________
# 


def create_tables():
    """Create the required tables for the book_hub database."""
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            # Create authors table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS authors (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    nationality VARCHAR(50),
                    birth_year INTEGER
                )
            """)

            # Create books table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id SERIAL PRIMARY KEY,
                    title VARCHAR(255) NOT NULL,
                    genre VARCHAR(50),
                    published_date DATE,
                    author_id INTEGER REFERENCES authors(id)
                )
            """)
            print("Database tables 'authors' and 'books' created successfully.")

if __name__ == "__main__":
    create_tables()
