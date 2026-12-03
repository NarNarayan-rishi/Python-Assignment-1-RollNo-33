# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 1, Question: 46
# Description: Write a program to accept five subject marks from the user and display their total.

# Accepting five marks
m1 = float(input("Enter marks for Subject 1: "))
m2 = float(input("Enter marks for Subject 2: "))
m3 = float(input("Enter marks for Subject 3: "))
m4 = float(input("Enter marks for Subject 4: "))
m5 = float(input("Enter marks for Subject 5: "))

total_marks = m1 + m2 + m3 + m4 + m5

print("\nTotal Marks obtained:", total_marks)
print("Percentage:", (total_marks / 500) * 100, "%")
