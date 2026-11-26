import json
from datetime import datetime

class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.file_name = "expenses.json"
        self.load_data()

    def load_data(self):
        """Load expenses from a file."""
        try:
            with open(self.file_name, "r") as file:
                self.expenses = json.load(file)
        except FileNotFoundError:
            self.expenses = []
        except json.JSONDecodeError:
            print("Error loading data. Starting with an empty expense list.")
            self.expenses = []

    def save_data(self):
        """Save expenses to a file."""
        try:
            with open(self.file_name, "w") as file:
                json.dump(self.expenses, file, indent=4)
        except Exception as e:
            print(f"Error saving data: {e}")

    def add_expense(self, amount, description, category):
        """Add a new expense."""
        try:
            expense = {
                "amount": amount,
                "description": description,
                "category": category,
                "date": datetime.now().strftime("%Y-%m-%d")
            }
            self.expenses.append(expense)
            self.save_data()
            print("Expense added successfully.")
        except Exception as e:
            print(f"Error adding expense: {e}")

    def view_summary(self):
        """View a summary of expenses."""
        summary = {}
        total = 0
        for expense in self.expenses:
            total += expense["amount"]
            category = expense["category"]
            summary[category] = summary.get(category, 0) + expense["amount"]

        print("\nMonthly Summary:")
        for category, amount in summary.items():
            print(f"{category}: ${amount:.2f}")
        print(f"Total: ${total:.2f}")

    def display_ui(self):
        """User interface for interacting with the expense tracker."""
        while True:
            print("\nExpense Tracker Menu:")
            print("1. Add Expense")
            print("2. View Summary")
            print("3. Exit")
            choice = input("Choose an option: ")

            if choice == "1":
                try:
                    amount = float(input("Enter the amount spent: "))
                    description = input("Enter a brief description: ")
                    category = input("Enter the category (e.g., food, transportation, entertainment): ")
                    self.add_expense(amount, description, category)
                except ValueError:
                    print("Invalid input. Please enter numeric values for the amount.")

            elif choice == "2":
                self.view_summary()

            elif choice == "3":
                print("Exiting Expense Tracker. Goodbye!")
                break

            else:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    tracker = ExpenseTracker()
    tracker.display_ui()
sum=2+3
print(sum)