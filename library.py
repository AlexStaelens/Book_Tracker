from database.database import insert_book

class Library:
    def __init__(self):
        self.books = []
    
    #Checking for duplicate books
    def add_book(self, book):
        for existing_book in self.books:
            if(existing_book.title.strip().casefold() == book.title.strip().casefold() 
               and existing_book.author.strip().casefold() == book.author.strip().casefold()):
                    
                print(f"{book.title} staat al in je bibliotheek!")
                return False
            
        self.books.append(book)
        return True
    
    #Avoids double ID's
    def generate_id(self):
        existing_ids = [
            int(book.id)
            for book in self.books
            if str(book.id).isdigit()
        ]
        
        return str(max(existing_ids, default=0) + 1)
            
    def remove_book(self, book_id):
        for book in self.books:
            if book.id == book_id:
                self.books.remove(book)
                print(f"{book.title} - {book.author} has been removed from your library.")
                return
        
        print("Book not found.")
    
    def change_status(self, book_id, new_status):
        valid_statuses = ["Library", "Reading", "Archive", "Dropped"]
        
        if new_status not in valid_statuses:
            print("Invalid status.")
            return
        for book in self.books:
            if book.id == book_id:
                book.status = new_status
                print(f"{book.title} status changed to {new_status}.")
                return
        
        print("Book not found.")
        
    #Show Methods
    def show_books(self):
        for book in self.books:
            print(book)
    
    def show_reading(self):

        for book in self.books:
            if book.status == "Reading":
                print(book)
    
    def show_archived(self):

        for book in self.books:
            if book.status == "Archived":
                print(book)
    
    def show_dropped(self):

        for book in self.books:
            if book.status == "Dropped":
                print(book)

    #Uses our database
    def save_book(self, book):
        
        book_id = insert_book(book.title, book.author, book.genre, book.year)
        
        if book_id is not None:
            book.id = str(book_id)
            return True
        
        return False