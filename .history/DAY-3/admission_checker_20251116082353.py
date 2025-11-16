print("=== Student Admission Checker ===")
try:
  score = int(input("Enter JAMB Score: "))
  department = input("Enter Department: ").lower()
  if department == "medicine":
    cutoff = 350
    if score >= cutoff:
      print("Congratulations, you are admitted into Medicine!")
    else:
      print("Sorry, you were not admitted.😔")
      print("Try again next year")


  # elif department == "engineering":
  #   cutoff = 250
  #     if score >= cutoff:
  #       print("Congratulations, you are admitted into Engineering!")
  #     else:
  #       print("Sorry, you were not admitted.")
  #       print("Try again next year")


  # elif department == "law":
  #   cutoff = 240
  #     if score >= cutoff:
  #       print("Congratulations, you are admitted into Law!")
  #     else:
  #       print("Sorry, you were not admitted.😔")
  #       print("Try again next year")


  # elif department == "business":
  #   cutoff = 180
  #     if score >= cutoff:
  #       print("Congratulations, you are admitted into Business!")
  #     else:
  #       print("Sorry, you were not admitted.")
  #       print("Try again next year")


  # else:
  #   print("Invalid Department! Try Medicine, Engineering, Law, or Business.")
  
except ValueError:
  
  print("score must be a number !!")