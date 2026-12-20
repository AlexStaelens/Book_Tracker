import sqlite3
import json
import os

# Hoofdmap van ons project
PROJECT_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Instellingenbestand openen
with open(os.path.join(PROJECT_FOLDER, "config.json"), "r") as file:
    config = json.load(file)

# Databaselocatie ophalen
DATABASE_PATH = os.path.join(PROJECT_FOLDER, config["database_path"])

def get_all_books():
    
    try:
        with sqlite3.connect(DATABASE_PATH) as dbconnectie:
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
    
    dbconnectie = None
    
    try:
        with sqlite3.connect(DATABASE_PATH) as dbconnectie:
            cursor = dbconnectie.cursor()
            
            #Controleren of het boek al bestaat
            query = """
                SELECT id FROM books
                WHERE LOWER(TRIM(title)) = ?
                AND LOWER(TRIM(author)) = ?
            """
            
            cursor.execute(query, (title.strip().lower(), author.strip().lower()))
            existing_book = cursor.fetchone()
            
            if existing_book:
                return existing_book[0]

            # Boek toevoegen als het nog niet bestaat
            query = """
                INSERT INTO books(title, author, genre, year)
                VALUES (?, ?, ?, ?)
            """
            
            cursor.execute(query, (title.strip(), author.strip(), genre, year))
            
            book_id = cursor.lastrowid
            
            dbconnectie.commit()
                
        print(f"Boek toegevoegd met ID {book_id}")
        return book_id

    except sqlite3.Error as e:
        print(f"Database fout: {e}")
        return None
    
    finally:
        if dbconnectie:
            dbconnectie.close()


def add_to_my_library(book_id, status="Library"):
    
    dbconnectie = None
    
    try:
        dbconnectie = sqlite3.connect(DATABASE_PATH)
        dbconnectie.execute("PRAGMA foreign_keys = ON")

        cursor = dbconnectie.cursor()

        query = """
            INSERT INTO my_library (book_id, status)
            VALUES (?, ?)
        """

        cursor.execute(query, (book_id, status))

        dbconnectie.commit()

        return True
    
    except sqlite3.IntegrityError:
        print("Dit boek staat al in My Library of bestaat niet")
        return False

    except sqlite3.Error as e:
        print(f"Database fout: {e}")
        return False

    finally:
        if dbconnectie:
            dbconnectie.close()


def get_my_library_books():

    dbconnectie = None

    try:
        dbconnectie = sqlite3.connect(DATABASE_PATH)
        cursor = dbconnectie.cursor()

        query = """
            SELECT
                books.id,
                books.title,
                books.author,
                books.genre,
                books.year,
                my_library.status

            FROM my_library

            INNER JOIN books
            ON my_library.book_id = books.id
        """

        cursor.execute(query)

        books = cursor.fetchall()

        return books

    except sqlite3.Error as e:
        print(f"Database fout: {e}")
        return []

    finally:
        if dbconnectie:
            dbconnectie.close()


def update_book_status(book_id, new_status):

    valid_statuses = ["Library", "Reading", "Archive", "Dropped"]

    if new_status not in valid_statuses:
        print("Ongeldige status!")
        return False

    dbconnectie = None

    try:
        dbconnectie = sqlite3.connect(DATABASE_PATH)
        cursor = dbconnectie.cursor()

        query = """
            UPDATE my_library
            SET status = ?
            WHERE book_id = ?
        """

        cursor.execute(query, (new_status, book_id))

        updated = cursor.rowcount

        dbconnectie.commit()

        return updated > 0

    except sqlite3.Error as e:
        print(f"Database fout: {e}")
        return False

    finally:
        if dbconnectie:
            dbconnectie.close()

def remove_from_my_library(book_id):

    dbconnectie = None

    try:
        dbconnectie = sqlite3.connect(DATABASE_PATH)
        cursor = dbconnectie.cursor()

        query = """
            DELETE FROM my_library
            WHERE book_id = ?
        """

        cursor.execute(query, (book_id,))

        removed = cursor.rowcount

        dbconnectie.commit()

        return removed > 0

    except sqlite3.Error as e:
        print(f"Database fout: {e}")
        return False

    finally:
        if dbconnectie:
            dbconnectie.close()




if __name__ == "__main__":
    
    books = get_all_books()
    
    print(f"Aantal boeken gevonden: {len(books)}")
    
    for book in books:
        print(book)