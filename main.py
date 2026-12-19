#main (belangrijk)
from book import Book
from library import Library



def main():
    void_library = Library()
    my_library = Library()
    
    
    boek1 = Book("1", "1984", "George Orwell", "Dystopie", "1949", "Reading")
    boek2 = Book("2", "Shadow Slave - Child of Shadows", "Guiltythree", "Fantasy", "2026", "Library")
    boek3 = Book("3", "Harry Potter and The Deadly Hallows", "J.K. Rowling", "Fantasy", "2007", "None")

    void_library.add_book(boek1)
    void_library.add_book(boek2)
    void_library.add_book(boek3)
    
    #TEST
    my_library.add_book(boek1)
    my_library.add_book(boek2)
    my_library.show_books()
    my_library.change_status("2", "Reading")
    my_library.show_reading()
    my_library.remove_book("2")
    my_library.show_books()

    
    while True:
        print("\n-=- BOOK TRACKER -=-")
        print("1. Void Library")
        print("2. My Library")
        print("3. Exit")

        choice = input("Keuze: ")
        
        #Void Library
        if choice == "1":
            while True:
                print("-=- VOID LIBRARY -=-")
            
                print("1. Toon alle boeken")
                print("2. Voeg boek toe aan My Library")
                print("3. Terug naar hoofdmenu")
            
                void_choice = input("Keuze: ")
            
                if void_choice == "1":
                    void_library.show_books()
                
                elif void_choice == "2":
                    #Eumerate - we lopen door lijst en vragen elk nummer op.
                    for index, book in enumerate(void_library.books, start=1):
                        print(f"{index}. {book.title} - {book.author}")

                    selection = input("\nGeef het ID-nummer van een boek: ")
                    
                    #Hierbij gaan we onze index gebruiken om het boek te selecteren (selection wordt naar int gezet)
                    if selection.isdigit():
                        index = int(selection)-1
                        
                        if 0 <= index < len(void_library.books):
                            selected_book = void_library.books[index]
                            
                            new_book = Book(selected_book.id,
                                            selected_book.title,
                                            selected_book.author,
                                            selected_book.genre, 
                                            selected_book.year,
                                            "Library"
                            )
                    
                            my_library.add_book(new_book)
                            print(f"\n{new_book.title} | is toegevoegd aan My Library!")
                        else:
                            print("Dit boeknummer bestaat niet.")
                        
                    else:
                        print("Dit is geen geldig boeknummer!")
                        break
                else:
                    print("Gelieve een geldig nummer in te voeren.")
                    break
        
        #My Library
        elif choice == "2":
            while True:
                
                print("-=- MY LIBRARY -=-")
                print("1. Toon mijn boeken")
                print("2. Voeg zelf een boek toe")
                print("3. Verwijder een boek")
                print("4. Verander de status van een boek")
                print("5. Toon mijn Reading List")
                print("6. Toon Archived books")
                print("7. Toon Dropped books list")
                print("8. Terug naar hoofdmenu")
                
                my_choice = input("Keuze: ")
                
                if my_choice == "1":
                    my_library.show_books()
                
                elif my_choice == "2":
                    title = input("Titel: ")
                    author = input("Auteur: ")
                    genre = input("Genre: ")
                    year = input("Publicatiejaar: ")
                    
                    #We gaan een ID zoeken dat nog niet gebruikt is. (Dit wordt vervangen: str(len(my_library.books) + 1))
                    existing_ids = [
                        int(book.id) 
                        for book in my_library.books 
                        if str(book.id).isdigit()
                    ]
                    
                    new_id = str(max(existing_ids, default=0) + 1)
                    book = Book(new_id, title, author, genre, year, "Library")

                    my_library.add_book(book)
                    print("Boek succesvol toegevoegd!")
                
                elif my_choice == "3":
                    my_library.show_books()
                    book_id = input("Geef het ID van het boek dat je wilt verwijderen: ")
                    my_library.remove_book(book_id)
                
                elif my_choice == "4":
                    my_library.show_books()
                    
                    book_id = input("Geef het ID van het boek: ")

                    print("\nBeschikbare statussen:")
                    print("1. Library")
                    print("2. Reading")
                    print("3. Archive")
                    print("4. Dropped")
                    
                    status_choice = input("Nieuwe status: ")
                    
                    statuses = {
                        "1": "Library",
                        "2": "Reading",
                        "3": "Archive",
                        "4": "Dropped"
                    }
                    
                    if status_choice in statuses:
                        my_library.change_status(book_id, statuses[status_choice])
                    else:
                        print("Ongeldige status!")
                    
                elif my_choice == "5":
                    print("\n-=- CURRENTLY READING -=-")
                    my_library.show_reading()
                
                elif my_choice == "6":
                    print("\n-=- ARCHIVED BOOKS -=-")
                    my_library.show_archived()
                
                elif my_choice == "7":
                    print("\n-=- DROPPED BOOKS -=-")
                    my_library.show_dropped()
                
                else:
                    break

        elif choice == "3":
            print("Book Tracker afgesloten!")
            break
    
    my_library.show_books()

main()

#if __name__ == '__main__':