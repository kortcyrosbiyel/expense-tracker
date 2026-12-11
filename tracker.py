#Expense Tracker - Installment 6. Author: Kurt Cyrus Viel T. Lopez. every job a function.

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
    print("Made by: ", name, " |  Installment 6")
    print("=" * 50)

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

def add_expense(expenses) :
    """Ask for one expense and appends it to the list."""
    item = input("Item? ")
    expenseAmount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": expenseAmount, "category": category})

    print(size_message(expenseAmount))

def show_expenses(expenses) :
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("   No expenses yet.")
    else :
        number = 1
        for expense in expenses :
            print(f"   {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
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
    print(f"   Subtotal:\t\t${subtotal}")
    print(f"   Tax ({tax_percent}%):\t\t${tax}")
    print(f"   Grand total:\t\t${total}")

    if total > budget :
        print(f"   Over budget by ${abs(left)}!")
    elif total > budget * 0.9 :
        print(f"   Careful: only ${left} left.")
    else :
        print(f"   Within budget. ${left} left.")

def main() :
    """Run the whole tracker."""
    expenses = []
    print_banner()

    name = input("\nWhat's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!\n")

    while True :
        print_menu()
        choice = input("Choose 1-4: ")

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