from book import *
class Library:
    def __init__(self):
        self.books = []
        self.removed_books = []  
    def add_book(self, book):
        self.books.append(book)
    def remove_book(self, title):
        for book in self.books:
            if book.Title == title:
             self.books.remove(book)
             self.removed_books.append(book)
             break
    def year_book(self, Year):
        for book in self.books:
            if book.Year == Year:
             book.show_info()
    def search_by_author(self, Author_name):
        for Author in self.books:
            if Author_name == Author.Author:
             Author.show_info()
        
    def show_info(self):
        print("Available books")
        for book in self.books:
         book.show_info()
        print("Removed books")
        for book in self.removed_books:
            book.show_info()
    def save_books(self):
     with open("Books.txt", "w", encoding="utf-8") as File:
         for book in self.books:
             File.write(book.Title + "\n")
             File.write(book.Author + "\n")
             File.write(str(book.Year) + "\n")
    def load_books(self): 
          with open("Books.txt", "r", encoding="utf-8") as File:
            Read = File.readlines()
            for i in range(len(Read)):
                Read[i] = Read[i].strip()
            print(Read)
            print(len(Read))
            for i in range(0, len(Read), 3):
                 Title = Read[i]
                 Author = Read[i + 1]
                 Year = Read[i + 2]
                 Years = int(Year)
                 Book12 = Book(Title, Author, Years)
                 self.add_book(Book12)
                 
    
        
        
        

        
    
    
        
        