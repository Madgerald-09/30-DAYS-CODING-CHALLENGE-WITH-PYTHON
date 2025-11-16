print("Welcome to Gerald's Bank😁")
pin = int(input("Enter your 4-digit pin: "))
balance = 10000 
if pin == 1234:
  print("Login Successful")
  print("\n MENU")
  print("1. Check Balance")
  print("2. Withdraw Money")
  print("3. Deposit Money")
  print("4. Exit")
  
  choose = int(input("\nEnter your choice (1-4) "))
  if choose == 1:
    print(f"Your balance is #10000")
  elif choose == 2:
    amount = int(input("Enter amount to withdraw: "))
    if amount <= balance:
      print(f"Insufficient funds")
    if amount >= balance:
      print(f"Withdrawal successful")
      balance -= amount
  elif choose == 3:
    amount = int(input("Enter amount to deposit: "))
    balance += amount
    print(f"Deposit successful! New balance: #{balance}")
  else:
    print("Invalid Option!")
else:
    print("Incorrect Pin")