from expense_tracker import ExpenseTracker


def menu():
    tracker = ExpenseTracker()

    while True:

        print("\n" + "=" * 45)
        print("      PERSONAL EXPENSE TRACKER")
        print("=" * 45)
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expense")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Expense Summary")
        print("7. Exit")
        print("=" * 45)

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            tracker.add_expense()

        elif choice == "2":
            tracker.view_expenses()

        elif choice == "3":
            tracker.search_expense()

        elif choice == "4":
            tracker.update_expense()

        elif choice == "5":
            tracker.delete_expense()

        elif choice == "6":
            tracker.summary()

        elif choice == "7":
            print("\nThank You for Using Personal Expense Tracker!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


if __name__ == "__main__":
    menu()