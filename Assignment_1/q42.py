# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 1, Question: 42
# Description: Write a program to demonstrate the use of the id() function for different variables.

# id() returns the unique memory address identifier of an object
a = 100
b = 100
c = "Python"

print("Value of a:", a, "| id(a):", id(a))
print("Value of b:", b, "| id(b):", id(b))
print("Note: In Python, small integers share the same memory location.")
print("id(a) == id(b):", id(a) == id(b))

print("\nValue of c:", c, "| id(c):", id(c))
