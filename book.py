class Book:
    def __init__(self, Title, Author, Year):
        self.Title = Title
        self.Author = Author
        self.Year = Year
    def show_info(self):
        print("The title is", self.Title)
        print("The author is", self.Author)
        print("The year is", self.Year)
