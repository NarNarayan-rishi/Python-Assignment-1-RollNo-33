# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 1, Question: 33
# Description: Write a program to create a list containing different data types.

# List with mixed data types: int, float, str, bool, list
mixed_list = [101, 89.5, "Dhruv Gupta", True, [1, 2, 3]]

print("Mixed data type list:", mixed_list)
for item in mixed_list:
    print(f"Item: {item:<15} | Type: {type(item)}")
