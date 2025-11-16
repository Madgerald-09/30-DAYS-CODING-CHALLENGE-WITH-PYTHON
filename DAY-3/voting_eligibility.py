name = input("Enter your full name: ")
age = int(input("How old are you: "))

if age >= 18:
  print(name, "you are eligible to vote.")
else:
  print(name, "you are NOT eligible to vote.")