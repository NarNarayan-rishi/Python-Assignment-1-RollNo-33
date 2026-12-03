# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 1, Question: 48
# Description: Write a program to demonstrate the use of print() with multiple variables and formatted output.

name = "Dhruv Gupta"
roll_no = 25000101033
percentage = 91.5

# 1. Using commas
print("1. Using commas:", name, roll_no, percentage)

# 2. Using sep and end parameters
print("2. Using sep parameter:", name, roll_no, percentage, sep=" | ")

# 3. Using format() method
print("3. Using format(): Name: {}, Roll: {}, Score: {:.2f}%".format(name, roll_no, percentage))

# 4. Using f-string
print(f"4. Using f-string: Name: {name}, Roll: {roll_no}, Score: {percentage:.2f}%")
