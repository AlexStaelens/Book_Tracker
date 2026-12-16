#main (belangrijk)
from book import Book
from library import Library



def main():
    library = Library()
    
    boek1 = Book("1", "1984", "George Orwell", "Dystopie", "1949", "Reading")
    boek2 = Book("2", "Shadow Slave - Child of Shadows", "Guiltythree", "Fantasy", "2026", "Library")
    boek3 = Book("3", "Harry Potter and The Deadly Hallows", "J.K. Rowling", "Fantasy", "2007", "None")
    print(boek1)
    print(boek2)
    print(boek3)

    #zonder library = Library() heb je geen object library, dus: 'Library.add_book(library, boek1)' doen.
    library.add_book(boek1)
    library.add_book(boek2)
    
    #We gaan nu met input werken in de plaats dan manueel boeken toevoegen.
    while True:
        print("\n-=- BOOK TRACKER -=-")
        print("1. Boek toevoegen")
        print("2. Toon alle boeken")
        print("3. Exit")

        choice = input("Keuze: ")

        if choice == "1":
            title = input("Titel: ")
            author = input("Auteur")
            
            book = Book(1, title, author, "/", "/", "Library")
            
            library.add_book(book)

            
        elif choice == "2":
            library.show_books()
        elif choice == "3":
            break
    
    library.show_books()

main()

#if __name__ == '__main__':