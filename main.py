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
    
    #Note -> voeg Void Library als choice toe.
    while True:
        print("\n-=- BOOK TRACKER -=-")
        print("1. Void Library")
        print("2. My Library")
        print("3. Exit")

        choice = input("Keuze: ")
        
        if choice == "1":
            print("-=- VOID LIBRARY -=-")
            
            print("1. Toon alle beschikbare boeken")
            print("2. Zoek een boek")
            print("3. Voeg boek toe aan My Library")
            print("4. Terug naar hoofdmenu")
            
            void_choice = input("Keuze: ")
            
            if void_choice == "1":
                title = input("Titel: ")
                author = input("Auteur")
                
                book = Book(1, title, author, "/", "/", "Library")
                
                library.add_book(book)
            
        elif choice == "2":
            print("-=- MY LIBRARY -=-")
            print("1. Toon mijn boeken")
            print("2. Voeg zelf een boek toe")
            print("3. Verwijder een boek")
            print("4. Verander de status van een boek")
            print("5. Terug naar hoofdmenu")
            library.show_books()
        elif choice == "3":
            break
    
    library.show_books()

main()

#if __name__ == '__main__':