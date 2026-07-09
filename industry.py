# Expense Tracker

total = 0

num_expenses = int(input("How many expenses do you want to enter? "))

for i in range(num_expenses):
    expense = float(input(f"Enter expense {i + 1}: "))
    total += expense

print("\nTotal Spent:", total)