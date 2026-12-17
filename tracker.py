#Laboratory No.6 : Installment 6: every job a function, Author: Mark John A. Rabago


def print_banner():
    """Print the opening banner of the expense tracker."""
    print("=" * 40)
    print("            EXPENSE TRACKER")
    print("       Know where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu options."""
    print("")
    print("MAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Print the goodbye message and closing footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Mark John A. Rabago  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount for the subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size message corresponding to an expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Prompt for item, amount, and category and append the record to expenses."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    record = {"item": item, "amount": amount, "category": category}
    expenses.append(record)
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Display all saved expenses in a numbered list."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
            number = number + 1


def show_total(expenses, tax_percent, budget):
    """Compute and display expense totals, tax, and budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal = subtotal + expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${grand_total}")
    if grand_total > budget:
        print(f"  Over budget by ${grand_total - budget}!")
    elif grand_total > budget * 0.90:
        print(f"  Careful: only ${budget - grand_total} left.")
    else:
        print(f"  Within budget. ${budget - grand_total} left.")


def main():
    """Run the expense tracker setup and interactive menu loop."""
    print_banner()
    expenses = []

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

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
            print_footer(name)
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
