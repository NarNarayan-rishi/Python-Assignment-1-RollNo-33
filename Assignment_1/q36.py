# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 1, Question: 36
# Description: Write a program to create a dictionary containing student details such as roll number, name and marks.

# Creating a dictionary for student details
student = {
    "roll_no": 25000101033,
    "name": "Dhruv Gupta",
    "branch": "CSE",
    "marks": 92.5
}

# Displaying dictionary
print("Student Details Dictionary:")
for key, value in student.items():
    print(f"{key}: {value}")
