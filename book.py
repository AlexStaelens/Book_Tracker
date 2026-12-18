#Dit is onze book frame voor nu

class Book:
    def __init__(self, id, title, author, genre, year, status):
        self.id = id
        self.title = title
        self.author = author
        self. genre = genre
        self.year = year
        self.status = status

    def __str__(self):
        return f"{self.title} - {self.author} | {self.genre} | {self.year} | Status: ({self.status})"
