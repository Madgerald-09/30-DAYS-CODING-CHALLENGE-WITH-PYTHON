# File: hours_converter.py
print("Welcome to my time converter! ")
hours = int(input("How many hours: "))
days = hours // 24
minutes = hours * 60
seconds = minutes * 60


print(f"{hours} hours is equivalent to {days} day(s) {minutes} minute(s) {seconds} second(s)")