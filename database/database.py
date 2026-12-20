import sqlite3
import os

print(os.getcwd())

def get_all_books():
    
    try:
        with sqlite3.connect("book_tracker.db") as dbconnectie:
            cursor = dbconnectie.cursor()
            query = "SELECT * FROM books"
            
            cursor.execute(query)
            books = cursor.fetchall()
            
        dbconnectie.close()
            
        return books

    except sqlite3.Error as e:
        print(f"Database: {e}")
        return []


if __name__ == "__main__":

    books = get_all_books()
    
    print(f"Aantal boeken gevonden: {len(books)}")
    
    for book in books:
        print(book)