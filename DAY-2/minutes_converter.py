# File: minutes_converter.py
print("Welcome to my time converter! ")
minutes = int(input("What the time in minutes: "))
hours = minutes // 60
seconds = minutes % 60
print(f"{minutes} minutes = {hours} hour(s) and {seconds} second(s)")