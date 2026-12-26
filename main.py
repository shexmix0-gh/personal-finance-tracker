
print("Welcome to Personal Finance Tracker!")

user_name = input("What is your name? ")

print(f"Hello, {user_name}!")

income = float(input("Enter your monthly income: "))
expenses = float(input("Enter your monthly expenses: "))

savings = income - expenses

print("Your monthly savings are:", savings)

if savings > 0:
    print("Great! You are saving money.")
elif savings == 0:
    print("You are spending all your income.")
else:
    print("Warning! Your expenses are higher than your income.")
