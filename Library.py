class library:
    def __init__(self, name, member_id, borrowed_books):
        self.__name = name
        self.__member_id = member_id
        self.__borrowed_books = borrowed_books

    def set_name(self, name):
        if name.strip()=="":
            print("name can not be empty")
        else:
            self.__name= name

    def get_name(self):
        return self.__name
    
    def get_borrowed_books(self):
        return list(self.__borrowed_books)

    def borrow_books(self, book_name):
        self.__borrowed_books.append(book_name)
        print(f"{book_name} has been borrowed")

    def return_break(self, book_name):
        self.__borrowed_books.pop(book_name)
        print(f"{book_name} has been returned")

    def show_info(self):
        print("list of books borrowed:")
        for book in self.__borrowed_books:
            print(book)
