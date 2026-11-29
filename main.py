from library import *
library = Library()
library.load_books()
while True:
 print("""Library Management
      1. Add book 2. Remove book 3. Show books 
      4. Search by Year 5.Search by Author 6. Exit
      Please Choose: """)
 choice = input("Please enter a number: ")
 choices = int(choice)
 if choices == 1:
     Title = input("Please enter a title: ")
     Author = input("Please enter an author's name: ")
     Year = int(input("Please enter a year: "))
     Book12 = Book(Title, Author, Year)
     library.add_book(Book12)
     library.save_books()
 elif choices == 2:
     Books = input("Please enter a title: ")
     library.remove_book(Books)
     library.save_books()
 elif choices == 3:
     library.show_info()
 elif choices == 4:
     Year = int(input("Please enter a year: "))
     library.year_book(Year)
 elif choices == 5:
     Author = input("Please enter an author's name: ")
     library.search_by_author(Author)
 elif choices == 6:
     break
