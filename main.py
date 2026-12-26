
print("Welcome to Personal Finance Tracker!")

user_name = input("What is your name? ")

print(f"Hello, {user_name}!")

income = float(input("Enter your monthly income: "))
expenses0 = float(input("Enter your monthly expenses: "))
expenses1 = float(input("Enter Food expenses:"))
expenses2 =(float(input("Enter Transport expenses:")))
expenses3 =(float(input("Enter other expenses:")))
totalexpenses = expenses0 + expenses1 + expenses2 + expenses3

savings = income - totalexpenses

print("Your monthly savings are:", savings)

if savings > 0:
    print("Great! You are saving money.")
elif savings == 0:
    print("You are spending all your income.")
else:
    print("Warning! Your expenses are higher than your income.")
