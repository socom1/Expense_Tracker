import json
import os
import datetime

DATA_FILE = "expenses.json"

def load_expenses():
    """Laws expenses from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_expenses(expenses):
    """Saves expenses to the JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(expenses, f, indent=4)
    except IOError as e:
        print(f"Error saving data: {e}")

def add_expense(expenses):
    """Prompts user to add a new expense."""
    print("\n--- Add New Expense ---")
    try:
        description = input("Description (e.g., Lunch): ").strip()
        if not description:
            print("Description cannot be empty.")
            return

        amount_str = input("Amount (e.g., 12.50): ").strip()
        amount = float(amount_str)
        
        category = input("Category (Optional, e.g., Food): ").strip()
        if not category:
            category = "Uncategorized"

        date = datetime.date.today().isoformat()

        expense = {
            "date": date,
            "description": description,
            "amount": amount,
            "category": category
        }
        
        expenses.append(expense)
        save_expenses(expenses)
        print("Expense added successfully!")
        
    except ValueError:
        print("Invalid amount. Please enter a number.")

def view_expenses(expenses):
    """Displays all expenses and total."""
    print("\n--- Your Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'Date':<12} | {'Description':<20} | {'Category':<15} | {'Amount':>10}")
    print("-" * 65)
    
    total = 0.0
    for e in expenses:
        print(f"{e['date']:<12} | {e['description']:<20} | {e['category']:<15} | ${e['amount']:>9.2f}")
        total += e['amount']
    
    print("-" * 65)
    print(f"{'TOTAL':<50} | ${total:>9.2f}")

def main():
    expenses = load_expenses()
    
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ").strip()
        
        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
