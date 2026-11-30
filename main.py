# Personal Expense Tracker

expenses = []

print("PERSONAL EXPENSE TRACKER")
print("Enter 'done' to finish.")

while True:
    item = input("\nEnter expense name: ")

    if item.lower() == "done":
        break

    try:
        amount = float(input("Enter amount: "))

        if amount < 0:
            print("Amount cannot be negative.")
            continue

        expenses.append((item, amount))

    except ValueError:
        print("Please enter a valid amount.")

print("\n--- EXPENSE SUMMARY ---")

for item, amount in expenses:
    print(item, ":", amount)

total = sum(amount for item, amount in expenses)

print("\nTotal Expenses:", total)

if expenses:
    print("Number of Expenses:", len(expenses))
    print("Average Expense:", total / len(expenses))
