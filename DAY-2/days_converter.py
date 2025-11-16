# File: days_converter.py
print("Welcome to my time converter! ")
day = int(input("How many days: "))
hours = day * 24
minutes = day * 60
seconds = minutes * 60
print(f"{day} day = {hours} hour(s) {minutes} minute(s) and {seconds} second(s)")