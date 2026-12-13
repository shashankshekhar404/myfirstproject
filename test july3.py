class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}")


class User:
    def __init__(self, name, max_books):
        self.name = name
        self.max_books = max_books
        self.borrowed_books = []

    def borrow_book(self, book):
        self.borrowed_books.append(book)
        print(f"{self.name} borrowed '{book.title}'")

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            print(f"{self.name} returned '{book.title}'")
        else:
            print("Book not found in borrowed list.")


class Student(User):
    def __init__(self, name):
        super().__init__(name, 3)

    def borrow_book(self, book):
        if len(self.borrowed_books) < self.max_books:
            super().borrow_book(book)
        else:
            print("Student borrowing limit reached (3 books).")


class Faculty(User):
    def __init__(self, name):
        super().__init__(name, 5)

    def borrow_book(self, book):
        if len(self.borrowed_books) < self.max_books:
            super().borrow_book(book)
        else:
            print("Faculty borrowing limit reached (5 books).")


# Example
book1 = Book("Python Basics", "John")
book2 = Book("Data Structures", "Alice")
book3 = Book("Machine Learning", "Bob")
book4 = Book("Database Systems", "David")

student = Student("Rahul")

student.borrow_book(book1)
student.borrow_book(book2)
student.borrow_book(book3)
student.borrow_book(book4)  # Exceeds limit

student.return_book(book2)

book1.display_info()

def longest_substring(s):
    start = 0
    max_len = 0
    longest = ""
    char_index = {}

    for end in range(len(s)):
        if s[end] in char_index and char_index[s[end]] >= start:
            start = char_index[s[end]] + 1

        char_index[s[end]] = end

        if end - start + 1 > max_len:
            max_len = end - start + 1
            longest = s[start:end + 1]

    return longest


# Example
s = "abccbcbb"
print("Longest substring:", longest_substring(s))

def fibonacci(n):
    a, b = 0, 1

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b


# Example
N = 8
fibonacci(N)


def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Function is about to execute...")

        result = func(*args, **kwargs)

        print("Function executed successfully.")
        return result

    return wrapper


@my_decorator
def display(name, age, city="Delhi"):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"City: {city}")


# Function Call
display("Sumit", 22, city="Bangalore")



def check_positive(func):
    def wrapper(num):
        if num > 0:
            return func(num)
        else:
            return "Invalid input! Enter a positive number."
    return wrapper

@check_positive
def cube(num):
    return num ** 3

print(cube(4))
print(cube(-2))

