from models import Book, Member, Magazine, DVD
book = Book("Python 101", 1, "A. Rao")
# create one Magazine and one DVD
mag=Magazine("Updates in Python",2,"E342-1")
dvd=DVD("Complete Python Bootcamp",3,600)
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)
# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)
# 2. trigger the borrow-limit error and the not-borrowed error, catching each
try:
    bob.borrow(mag)
    print("Bob borrowed:",mag.describe())
    bob.borrow(dvd)
except ValueError as e:
    print("Could not borrow:",e)
try:
    bob.return_item(dvd)
except ValueError as e:
    print("Could not return:",e)
# 3. Polymorphism: one loop, no type checks
items = [book,mag,dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))
# 4. Class attribute shared by all objects
print("Total items created:", Book.total_items)

