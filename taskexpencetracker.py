# Personal Expense Tracker

expenses = []


# Load Expenses from File
def load_expenses():
    try:
        file = open("expenses.txt", "r")
        data = file.readlines()
        file.close()

        def load_data(index):
            if index < len(data):
                amount, category, date = data[index].strip().split("|")
                expenses.append({
                    "amount": float(amount),
                    "category": category,
                    "date": date
                })
                load_data(index + 1)

        load_data(0)

    except FileNotFoundError:
        pass


# Save Expenses to File
def save_expenses():
    file = open("expenses.txt", "w")

    data = "\n".join(
        f"{e['amount']}|{e['category']}|{e['date']}"
        for e in expenses
    )

    file.write(data)
    file.close()


# Add Expense
def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/Shopping/Other): ")
    date = input("Enter date (YYYY-MM-DD): ")

    expense = {
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)

    print("Expense added successfully!")


# View All Expenses
def view_expenses():
    print("\n---- All Expenses ----")
    print("Amount\tCategory\tDate")
    print("--------------------------------")

    def display(index):
        if index < len(expenses):
            e = expenses[index]
            print(f"{e['amount']}\t{e['category']}\t\t{e['date']}")
            display(index + 1)

    display(0)


# Search Expenses
def search_expenses():
    choice = input("Search by category or date? (c/d): ")

    if choice.lower() == "c":
        value = input("Enter category: ")
        search_type = "category"

    elif choice.lower() == "d":
        value = input("Enter date: ")
        search_type = "date"

    else:
        print("Invalid choice")
        return

    print("\n---- Search Results ----")
    print("Amount\tCategory\tDate")
    print("--------------------------------")

    def search(index):
        if index < len(expenses):
            e = expenses[index]

            if e[search_type].lower() == value.lower():
                print(f"{e['amount']}\t{e['category']}\t\t{e['date']}")

            search(index + 1)

    search(0)


# Show Total Spent
def show_total():
    total = sum(e["amount"] for e in expenses)
    print("Total Spent:", total)


# Main Menu
def menu():
    print("\n===== Personal Expense Tracker =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expenses")
    print("4. Show Total Spent")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
        menu()

    elif choice == "2":
        view_expenses()
        menu()

    elif choice == "3":
        search_expenses()
        menu()

    elif choice == "4":
        show_total()
        menu()

    elif choice == "5":
        save_expenses()
        print("Goodbye! Data saved to expenses.txt")

    else:
        print("Invalid choice")
        menu()


load_expenses()
menu()