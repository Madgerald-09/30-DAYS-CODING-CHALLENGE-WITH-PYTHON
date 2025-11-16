# File: age_checker.py
print("Fill in correctly")
birth_year = int(input("Birth year? "))
current_year = 2025
current_age = current_year - birth_year


if current_age < 18:
  print(current_age, "years old")
  print("You d small")
else:
  print(current_age, "years old")
  print("You get luck")