# Expense Tracker - Installment 6: every job a function
# Made by: Nawaf I. Jimenez | Installment 6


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
    print("Made by: Nawaf I. Jimenez | Installment 6")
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


def add_expense(expenses):
    """Ask for one expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    number = 1
    for e in expenses:
        print(f"  {number}. {e['item']} ({e['category']}):\t${e['amount']}")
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
    print(f" | ${subtotal}")
    print(f"Tax ({tax_percent}%):")
    print(f" | ${tax_amount}")
    print("Grand total:")
    print(f" | ${grand_total}")

    if grand_total > budget:
        print("Over budget by")
        print(f" | ${over_amount}!")
    elif grand_total > (0.9 * budget):
        print("Careful: only")
        print(f" | ${left_amount} left.")
    else:
        print("Within budget.")
        print(f" | ${left_amount} left.")


def main():
    """Run the whole program."""
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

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