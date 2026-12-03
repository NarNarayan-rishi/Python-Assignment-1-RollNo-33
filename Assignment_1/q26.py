# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 1, Question: 26
# Description: Write a program to accept a number as a string and convert it into an integer.

# Accepting a number as a string from user
user_input = input("Enter a numeric string: ")

# Display original type
print("Original input:", user_input, "| Type:", type(user_input))

# Converting string to integer
converted_num = int(user_input)
print("Converted to integer:", converted_num, "| Type:", type(converted_num))
print("Converted number + 10 =", converted_num + 10)
