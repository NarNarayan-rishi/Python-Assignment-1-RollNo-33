# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 1, Question: 37
# Description: Write a program to create a dictionary containing five countries and their capitals.

# Dictionary of countries and their capitals
country_capitals = {
    "India": "New Delhi",
    "Japan": "Tokyo",
    "France": "Paris",
    "Germany": "Berlin",
    "Australia": "Canberra"
}

print("Countries and their Capitals:")
for country, capital in country_capitals.items():
    print(f"The capital of {country} is {capital}")
