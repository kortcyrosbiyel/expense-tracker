#Expense Tracker - Installment 7: remembers and never crashes. Author: Kurt Cyrus Viel T. Lopez.

def print_banner() :
    """Print the program banner."""
    print("=" * 50)
    print("\t\tEXPENSE TRACKER\n \tA tool to log your expenses.")
    print("=" * 50)

def print_menu() :
    """Print the main menu."""
    print("\nMAIN MENU" \
    "\n [1] Add an expense" \
    "\n [2] View all expenses" \
    "\n [3] Show total spent" \
    "\n [4] Exit")

def print_footer(name) :
    """Print the footer with the author's name."""
    print("-" * 50)
    print("Made by:", name, " |  Installment 7")
    print("=" * 50)

def ask_number(prompt) :
    """Ask until the user types a number. Return it as a float."""
    while True :
        try :
            return float(input(prompt))
        except ValueError :
            print("   Please enter a number, e.g. 4.50")

def calculate_tax(subtotal, tax_percent) :
    """Return the tax for a subtotal."""
    return tax_percent / 100 * subtotal

def size_message(expenseAmount) :
    """Return the size message based on the inputted amount."""
    if expenseAmount > 200 :
        return "   Huge expense - are you sure?"
    elif expenseAmount > 100 :
        return "   Big expense."
    elif expenseAmount > 50 :
        return "   Moderate expense."
    elif expenseAmount <= 50 :
        return "   Small expense."

def load_expenses() :
    """Read expense.csv and return the list of expenses."""
    expenses = []
    try :
        with open("expenses.csv", "r") as file :
            for line in file :
                line = line.strip()
                if line == "" :
                    continue
                parts = line.split(",")
                expenses.append({"item": parts[0], "amount": float(parts[1]), "category": parts[2]})
            print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError :
        print("No saved expenses yet.")
    return expenses

def save_expenses(expenses) :
    """Rewrite expenses.csv with every expense."""
    with open("expenses.csv", "w") as file :
        for expense in expenses :
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")

def add_expense(expenses) :
    """Ask for one expense and appends it to the list."""
    item = input("Item? ").strip().replace(",", "")
    expenseAmount = ask_number("Amount? ")
    category = input("Category? ").strip().lower().replace(",", "")
    expenses.append({"item": item, "amount": expenseAmount, "category": category})

    print(size_message(expenseAmount))

    save_expenses(expenses)

def show_expenses(expenses) :
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("   No expenses yet.")
    else :
        number = 1
        for expense in expenses :
            print(f"   {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
            number += 1

def show_total(expenses, tax_percent, budget) :
    """Print the count, totals, and budget verdict."""
    subtotal = 0
    expenseCount = 0
    for expense in expenses :
        subtotal += expense["amount"]
        expenseCount += 1

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = budget <= total
    left = budget - total

    print(f"   Expenses:\t\t{expenseCount}")
    print(f"   Subtotal:\t\t${subtotal:.2f}")
    print(f"   Tax ({tax_percent}%):\t\t${tax:.2f}")
    print(f"   Grand total:\t\t${total:.2f}")

    if total > budget :
        print(f"   Over budget by ${abs(left):.2f}!")
    elif total > budget * 0.9 :
        print(f"   Careful: only ${left:.2f} left.")
    else :
        print(f"   Within budget. ${left:.2f} left.")

def main() :
    """Run the whole tracker."""
    expenses = []
    print_banner()
    expenses = load_expenses()

    name = input("\nWhat's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your bugdet? ")
    print(f"Welcome, {name}!\n")

    while True :
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1" :
            add_expense(expenses)
        
        elif choice == "2" :
            show_expenses(expenses)

        elif choice == "3" :
            show_total(expenses, tax_percent, budget)

        elif choice == "4" :
            print("Goodbye, ", name + "!")
            break

        else :
            print("Please choose 1, 2, 3, or 4.")

    print_footer("Kurt Cyrus Viel T. Lopez")

main()