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
    library.add_book(boek3)
    
    library.show_books()

main()

#if __name__ == '__main__':