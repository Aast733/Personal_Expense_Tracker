import csv
from datetime import datetime
from expense import Expense


class ExpenseTracker:

    def __init__(self):
        self.expenses = []
        self.load_expenses()

    def load_expenses(self):
        try:
            with open("expenses.csv", "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)

                for row in reader:
                    if len(row) == 5:
                        expense = Expense(
                            int(row[0]),
                            row[1],
                            float(row[2]),
                            row[3],
                            row[4]
                        )
                        self.expenses.append(expense)

        except FileNotFoundError:
            pass

    def save_expenses(self):
        with open("expenses.csv", "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(
                ["ID", "Title", "Amount", "Category", "Date"]
            )

            for expense in self.expenses:
                writer.writerow([
                    expense.expense_id,
                    expense.title,
                    expense.amount,
                    expense.category,
                    expense.date
                ])

    def generate_id(self):
        if not self.expenses:
            return 101

        return max(exp.expense_id for exp in self.expenses) + 1

    def validate_date(self, date_text):
        try:
            datetime.strptime(date_text, "%d-%m-%Y")
            return True
        except ValueError:
            return False

    def add_expense(self):

        title = input("Enter Expense Title: ")

        while True:
            try:
                amount = float(input("Enter Expense Amount: "))

                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue

                break

            except ValueError:
                print("Invalid amount. Enter numeric value.")

        category = input("Enter Expense Category: ")

        while True:

            date = input(
                "Enter Expense Date (DD-MM-YYYY) or leave blank: "
            )

            if date == "":
                date = datetime.now().strftime("%d-%m-%Y")
                print(f"Today's Date Selected : {date}")
                break

            if self.validate_date(date):
                break

            print("Invalid Date Format!")

        expense = Expense(
            self.generate_id(),
            title,
            amount,
            category,
            date
        )

        self.expenses.append(expense)

        self.save_expenses()

        print("\nExpense Added Successfully!\n")

    def view_expenses(self):

        if not self.expenses:
            print("\nNo Expense Found\n")
            return

        print("\n" + "-" * 75)
        print(
            f"{'ID':<6}"
            f"{'TITLE':<20}"
            f"{'AMOUNT':<12}"
            f"{'CATEGORY':<18}"
            f"{'DATE'}"
        )

        print("-" * 75)

        for expense in self.expenses:
            print(
                f"{expense.expense_id:<6}"
                f"{expense.title:<20}"
                f"{expense.amount:<12}"
                f"{expense.category:<18}"
                f"{expense.date}"
            )

        print("-" * 75)
    def search_expense(self):

            if not self.expenses:
               print("\nNo Expense Found\n")
               return

            try:
                search_id = int(input("Enter Expense ID to Search: "))
            except ValueError:
                print("Invalid ID!")
                return

            for expense in self.expenses:

                if expense.expense_id == search_id:

                    print("\nExpense Found")
                    print("-" * 40)
                    print(f"ID       : {expense.expense_id}")
                    print(f"Title    : {expense.title}")
                    print(f"Amount   : ₹{expense.amount}")
                    print(f"Category : {expense.category}")
                    print(f"Date     : {expense.date}")
                    return

            print("Expense Not Found!")

    def update_expense(self):

        try:
            expense_id = int(input("Enter Expense ID to Update: "))
        except ValueError:
            print("Invalid ID!")
            return

        for expense in self.expenses:

            if expense.expense_id == expense_id:

                expense.title = input("Enter New Title: ")

                while True:
                    try:
                        expense.amount = float(input("Enter New Amount: "))
                        if expense.amount <= 0:
                            print("Amount must be greater than zero.")
                            continue
                        break
                    except ValueError:
                        print("Invalid Amount!")

                expense.category = input("Enter New Category: ")

                while True:

                    date = input("Enter New Date (DD-MM-YYYY): ")

                    if self.validate_date(date):
                        expense.date = date
                        break

                    print("Invalid Date!")

                self.save_expenses()

                print("\nExpense Updated Successfully!\n")
                return

        print("Expense Not Found!")

    def delete_expense(self):

        try:
            expense_id = int(input("Enter Expense ID to Delete: "))
        except ValueError:
            print("Invalid ID!")
            return

        for expense in self.expenses:

            if expense.expense_id == expense_id:

                self.expenses.remove(expense)
                self.save_expenses()

                print("Expense Deleted Successfully!")
                return

        print("Expense Not Found!")

    def summary(self):

        if not self.expenses:
            print("\nNo Expense Available\n")
            return

        total = sum(exp.amount for exp in self.expenses)

        print("\n========== EXPENSE SUMMARY ==========")
        print(f"Total Expenses : {len(self.expenses)}")
        print(f"Total Amount   : ₹{total:.2f}")

        category_total = {}

        for expense in self.expenses:

            if expense.category in category_total:
                category_total[expense.category] += expense.amount
            else:
                category_total[expense.category] = expense.amount

        print("\nCategory-wise Summary")

        for category, amount in category_total.items():
            print(f"{category:<15} : ₹{amount:.2f}")