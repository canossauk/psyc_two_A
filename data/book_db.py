# 
#  Import LIBRARIES
import datetime
#  Import FILES
#  ______________________
# 

def get_books_data(author_ids):
    return [
        ("Pride and Prejudice", "Romance", datetime.date(1813, 1, 28), author_ids[0]),
        ("1984", "Dystopian", datetime.date(1949, 6, 8), author_ids[1]),
        ("Harry Potter and the Sorcerer's Stone", "Fantasy", datetime.date(1997, 6, 26), author_ids[2]),
        ("Norwegian Wood", "Romance", datetime.date(1987, 9, 4), author_ids[3]),
        ("One Hundred Years of Solitude", "Magic Realism", datetime.date(1967, 5, 30), author_ids[4])
    ]
