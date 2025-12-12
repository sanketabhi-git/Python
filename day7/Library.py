class Book():
    def __init__(self,id,title,author,status):
        self.id=id
        self.title=title
        self.author=author
        self.status=status

    def __str__(self):
        return f"{self.title} by {self.author}"

    def __repr__(self):
            return f"{self.title} by {self.author}"


class Member():
    def __init__(self,m_id,m_name):
        self.m_id=m_id
        self.m_name=m_name
        self.m_list = []



class Library():
    def __init__(self):
        self.books=[]
        self.members=[]

    def addBook(self,book):
        self.books.append(book)


    def addMember(self,member):
        self.members.append(member)


    def display_Books(self):
        for book in self.books:
            print("Book Id: ",book.id,"\nBook Title:",book.title,"\nBook Author: ",book.author,"\nBook Status: ",book.status)
            print("=="*18)


    def display_members(self):

        for member in self.members:
            issued_books = [str(book) for book in member.m_list]
            print("Member Id: ", member.m_id, "\nMember Name:", member.m_name, "\nBook Issued: ",issued_books)
            print("==" * 18)

    def borrow_books(self,member_id,book_id):
        for book in self.books:
            if book.id ==book_id:
                for member in self.members:
                    if member.m_id==member_id:
                        if book.status=='available':
                            book.status='issued'
                            member.m_list.append(book)
                        else:
                            print("Not Available")


    def return_books(self,member_id,book_id):
        for book in self.books:
            if book.m_id==book_id:
                for member in self.members:
                    if member.m_id==book_id:
                        if book.status=='issued':
                            book.status='available'
                            member.m_list.remove(book)


library=Library()

library.addBook(Book(1,  "1984", "George Orwell","available"))
library.addBook(Book(2,  "To Kill a Mockingbird", "Harper Lee","available"))
library.addBook(Book(3,  "The Great Gatsby", "F. Scott Fitzgerald","available"))
print("Books Successfully Added")
print("==" * 18)
print("==" * 18)

library.addMember(Member(101, "Alice"))
library.addMember(Member(102, "Bob"))
print("Members Successfully Added")
print("==" * 18)
print("==" * 18)
print("==============Book Information===================")
library.display_Books()
print("==============Members Information===================")
library.display_members()
print("Borrowing Book.............................")
library.borrow_books(101,1)
print("==============Book Information===================")
library.display_Books()
print("==============Members Information===================")
library.display_members()
print("Borrowing Book.............................")
library.borrow_books(101,2)
print("==============Book Information===================")
library.display_Books()
print("Borrowing Book.............................")
library.borrow_books(102,3)
print("==============Book Information===================")
library.display_Books()
print("==============Members Information===================")
library.display_members()