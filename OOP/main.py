class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        print(f"{self.title} - {self.author} ({self.pages} pages)")


book_1 = Book('ვეფხისტყაოსანი', 'შოთა რუსთაველი', 320)
book_2 = Book('1984', 'ჯორჯ ორველი', 328)
book_1.info()
book_2.info()


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height


rectangle = Rectangle(4, 6)
print(rectangle.area())
print(rectangle.perimeter())
print(rectangle.is_square())


class Student:
    university = "TSU"

    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            print("Grade must be between 0 and 100")

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)


student_1 = Student('Giorgi')
student_2 = Student('Mariami')

student_1.add_grade(90)
student_1.add_grade(80)
student_1.add_grade(100)

print(student_1.average())
print(student_2.average())
print(student_1.grades)
print(student_2.grades)


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive")
            return
        if amount > self.balance:
            print("Insufficient funds")
            return
        self.balance -= amount

    def show_balance(self):
        print(f"{self.owner}: {self.balance} GEL")


account = BankAccount('Nino', 100)
account.deposit(50)
account.withdraw(500)
account.withdraw(70)
account.show_balance()