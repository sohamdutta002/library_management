# QA

1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?
libraryitem is abstract because its structure is shared by other types like books, magazines, dvds. Thus, the content structure remains consistent. If DVD forgets to write late_fee() then we will be unable to calculate the amount of late fees when someone returns a DVD late.

2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?
__available is treated as a private variable. We use is_available() to access the variable, it acts as a getter method.

3. What is the difference between LibraryItem.total_items and self.title?
total_items is a class attribute that's why it is LibraryItem.total_items as it belongs to LibraryItem abstract class. This variable is shared by all the items inheriting the abstract class. self.title is an instance attribute, each instance has its unique title, it is not shared by instances.
