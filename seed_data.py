

# 
#  Import LIBRARIES
#  Import FILES
from database import get_db_connection
from data.authors_db import get_authors_data
from data.book_db import get_books_data
#  ______________________
# 


def seed_database():
    """Insert mock data into authors and books tables."""
    authors_data = get_authors_data()
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            print("Inserting mock authors...")
            inserted_author_ids = []
            for author in authors_data:
                cur.execute("""
                    INSERT INTO authors (name, nationality, birth_year)
                    VALUES (%s, %s, %s)
                    RETURNING id
                """, author)
                author_id = cur.fetchone()[0]
                inserted_author_ids.append(author_id)

            books_data = get_books_data(inserted_author_ids)

            print("Inserting mock books...")
            for book in books_data:
                cur.execute("""
                    INSERT INTO books (title, genre, published_date, author_id)
                    VALUES (%s, %s, %s, %s)
                """, book)
            
            print("Successfully inserted 5 rows of mock data into authors and books tables.")

if __name__ == "__main__":
    seed_database()
