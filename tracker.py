# Expense Tracker - Installment 7: remembers and never crashes
# Made by: Nawaf I. Jimenez | Installment 7


def print_banner():
    """Print the program banner."""
    print("EXPENSE TRACKER")
    print("Know where your money goes.")
    print("=========================")


def print_menu():
    """Print the main menu."""
    print("MAIN MENU")
    print("[1] Add an expense")
    print("[2] View all expenses")
    print("[3] Show total spent")
    print("[4] Exit")


def print_footer(name):
    """Print the footer."""
    print("----------------------------------------")
    print("Made by: Nawaf I. Jimenez | Installment 7")
    print("========================================")


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for the subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size message for an amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user types a number. Return it as a float."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load expenses.csv once and return the list of records."""
    expenses = []
    try:
        file = open("expenses.csv", "r")
    except FileNotFoundError:
        print("No saved expenses yet.")
        return expenses
    for line in file:
        line = line.strip()
        if line == "":
            continue
        parts = line.split(",")
        if len(parts) != 3:
            continue
        try:
            amount = float(parts[1])
        except ValueError:
            continue
        expenses.append({"item": parts[0], "amount": amount, "category": parts[2]})
    file.close()
    print(f"Loaded {len(expenses)} saved expenses.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with every expense."""
    file = open("expenses.csv", "w")
    for e in expenses:
        file.write(f"{e['item']},{e['amount']},{e['category']}\n")
    file.close()


def add_expense(expenses):
    """Ask for one expense, add it to the list, then save."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))
    save_expenses(expenses)


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    number = 1
    for e in expenses:
        print(f"  {number}. {e['item']} ({e['category']}):\t${e['amount']:.2f}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and the budget verdict."""
    count = len(expenses)
    subtotal = 0.0
    for e in expenses:
        subtotal += e["amount"]
    tax_amount = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax_amount
    left_amount = budget - grand_total
    over_amount = grand_total - budget

    print("Expenses:")
    print(f" | {count}")
    print("Subtotal:")
    print(f" | ${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):")
    print(f" | ${tax_amount:.2f}")
    print("Grand total:")
    print(f" | ${grand_total:.2f}")

    if grand_total > budget:
        print("Over budget by")
        print(f" | ${over_amount:.2f}!")
    elif grand_total > (0.9 * budget):
        print("Careful: only")
        print(f" | ${left_amount:.2f} left.")
    else:
        print("Within budget.")
        print(f" | ${left_amount:.2f} left.")


def main():
    """Run the whole program."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()