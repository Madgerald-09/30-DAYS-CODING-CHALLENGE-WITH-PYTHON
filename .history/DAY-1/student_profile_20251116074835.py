print("Welcome. Please endeavour to fill the details correctly")
name = input("Enter your name: ")
occupation = input("What's Your Occupation? ")
favorite_food = input("What's Your Favorite Food? ")
language = input("What Language Do You Speak? ")
age = str(input("How Old Are You? "))
residence = input("Where Do You Reside? ")
hobbies = input("What are your hobbies? ")
bio = input("Write a short note about yourself: ")

print("Thanks.")
print("Wait for your profile...")
print("STUDENT PROFILE👌")

# Using f-string
print(f"My name is {name}, I am a {occupation}, I love {favorite_food}, I speak {language}.\nI am {age} years old and I live in {residence}. My hobbies are {hobbies}.\n{bio}")

# Using commas
print("My name is", name, "I am an", occupation, "I love", favorite_food, "I speak", language, "\nI am", age, "years old and I live in", residence, "\n", bio)

# Using string concatenation
print("My name is " + name + " I am " + occupation + " I love " + favorite_food + " I speak " + language + " \nI am " + age + " years old and I live in " + residence + " \n " + bio)

print("Thanks for participating👏🍾")