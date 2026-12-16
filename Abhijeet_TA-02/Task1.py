#Library Management System

class Book:
    def __init__(self, book_id, title, author, available_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available_copies = available_copies

    def addQuantity(self, quantity):
        self.available_copies += quantity

    def reduceQuantity(self, quantity):
        self.available_copies -= quantity

        

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = 0
        self.fines = 0

    def addFine(self, amt):
        self.fines += amt

    def borrowBook(self):
        self.borrowed_books += 1

    def returnBook(self):
        self.borrowed_books -= 1



class Library:

    books_input = [input(book_id, title, author, available_copies)]
    members_input = [input(member_id, name)]





    def borrow(self):
        if (borrowed_books < 3):
            if(fines <= 50):
                if( available_copies > 0):

                else:
                    print("No copies left")
            else:
                print("Fines exceed 50")
        else:
            print("4th book - limit exceeded")

    def return_book(self):
        if (borrowed_books > 0):
            
        else:
            print(memberid + " never borrowed "+ bookid)

