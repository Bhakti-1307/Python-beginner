def split_expenses():
    expenses = {}
    
    # 1. Collect inputs
    while True:
        name = input("Enter friend's name (or 'done'): ").strip()
        if name.lower() == 'done' or not name:
            break
        expenses[name] = float(input(f"How much did {name} pay? "))

    if not expenses:
        print("No expenses entered.")
        return

    # 2. Run calculations
    total = sum(expenses.values())
    avg = total / len(expenses)
    
    print(f"\nTotal Bill: {total:.2f} | Average Share: {avg:.2f}\n")

    # 3. Output crisp results
    for name, paid in expenses.items():
        bal = paid - avg
        if bal > 0:
            print(f"-> {name} gets back: {bal:.2f}")
        elif bal < 0:
            print(f"-> {name} owes: {abs(bal):.2f}")
        else:
            print(f"-> {name} is even!")

# Call the function to run the program
split_expenses()
