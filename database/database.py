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

def insert_book(title, author, genre, year):
    
    try:
        with sqlite3.connect("book_tracker.db") as dbconnectie:
            cursor = dbconnectie.cursor()
            
            query = """
                INSERT INTO books(title, author, genre, year)
                VALUES (?, ?, ?, ?)
            """
            
            cursor.execute(query, (title, author, genre, year))
            
            book_id = cursor.lastrowid
            
            dbconnectie.commit()
        
        dbconnectie.close()
        
        print(f"Boek toegevoegd met ID {book_id}")
        return book_id

    except sqlite3.Error as e:
        print(f"Database fout: {e}")
        return None

if __name__ == "__main__":
    
    insert_book("Dune", "Frank Herbert", "Sciencefiction", "1965")
    
    books = get_all_books()
    
    print(f"Aantal boeken gevonden: {len(books)}")
    
    for book in books:
        print(book)