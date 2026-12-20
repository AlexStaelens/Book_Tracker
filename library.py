from book import Book
from database.database import (
    get_all_books,
    insert_book,
    add_to_my_library,
    get_my_library_books,
    update_book_status,
    remove_from_my_library
)

import csv
import os

class Library:
    def __init__(self, library_type="my_library"):

        self.library_type = library_type
        self.books = []

        self.load_books()
    
    def load_books(self):

        if self.library_type == "void":
            rows = get_all_books()
        else:
            rows = get_my_library_books()

        self.books = []

        for row in rows:

            if self.library_type == "void":

                book = Book(
                    str(row[0]),
                    row[1],
                    row[2],
                    row[3],
                    row[4],
                    "None"
                )

            else:

                book = Book(
                    str(row[0]),
                    row[1],
                    row[2],
                    row[3],
                    row[4],
                    row[5]
                )

            self.books.append(book)
    
    #Checking for duplicate books
    def add_book(self, book):
        if self.library_type != "my_library":
            print("Gebruik de database om Book Void uit te breiden.")
            return False

        # Boek bestaat mogelijk al in de algemene database
        book_id = insert_book(
            book.title,
            book.author,
            book.genre,
            book.year
        )

        if book_id is None:
            return False

        # Boek koppelen aan My Library
        if add_to_my_library(book_id, book.status):

            self.load_books()

            return True

        return False

            
    def remove_book(self, book_id):
        if remove_from_my_library(book_id):

            self.load_books()

            print("Boek succesvol verwijderd!")

        else:
            print("Boek niet gevonden.")
    
    def change_status(self, book_id, new_status):
        if update_book_status(book_id, new_status):

            self.load_books()

            print("Status succesvol aangepast!")

        else:
            print("Status kon niet worden aangepast.")
        
    #Show Methods
    def show_books(self):
        if not self.books:
            print("Geen boeken gevonden.")
            return

        for book in self.books:
            print(book)
    
    def show_reading(self):

        for book in self.books:
            if book.status == "Reading":
                print(book)
    
    def show_archived(self):

        for book in self.books:
            if book.status == "Archive":
                print(book)
    
    def show_dropped(self):

        for book in self.books:
            if book.status == "Dropped":
                print(book)
                
                
                

    def export_csv(self):

        # Alleen My Library exporteren
        if self.library_type != "my_library":
            print("Alleen My Library kan geëxporteerd worden.")
            return

        self.load_books()

        if not self.books:
            print("Geen boeken om te exporteren.")
            return

        # Exportmap maken
        os.makedirs("exports", exist_ok=True)

        filename = os.path.join("exports", "my_library.csv")

        with open(filename, "w", newline="", encoding="utf-8-sig") as file:

            writer = csv.writer(file)

            # Kolomnamen
            writer.writerow([
                "ID",
                "Title",
                "Author",
                "Genre",
                "Year",
                "Status"
            ])

            # Boeken exporteren
            for book in self.books:
                writer.writerow([
                    book.id,
                    book.title,
                    book.author,
                    book.genre,
                    book.year,
                    book.status
                ])

        print(f"CSV succesvol geëxporteerd naar: {filename}")