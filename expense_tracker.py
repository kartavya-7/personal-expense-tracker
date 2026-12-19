from datetime import datetime
import csv
import os
file_path = "expense.csv"
expense = {
    "Food": 0,
    "Transportation": 0,
    "Shopping": 0,
    "Rent": 0,
    "Health": 0,
    "Utilities": 0,
    "Miscellaneous": 0
}

transactions = []

def add_expense():
    selected_category=category_list()
    while True:
        amount = (input("ENTER AMOUNT: "))
        try:
            amount = float(amount)
            if amount <= 0:
                print("INVALID AMOUNT!")
                continue
            else:
                match selected_category:
                    case 1:
                        expense["Food"] += amount
                    case 2:
                        expense["Transportation"] += amount
                    case 3:
                        expense["Shopping"] += amount
                    case 4:
                        expense["Rent"] += amount
                    case 5:
                        expense["Health"] += amount
                    case 6:
                        expense["Utilities"] += amount
                    case 7:
                        expense["Miscellaneous"] += amount
                break
        except ValueError:
            print("PLEASE ENTER A VALID AMOUNT!")
            continue
    description = input("ENTER DESCRIPTION: ")
    while True:
        date = input("ENTER DATE (DD-MM-YYYY): ")
        try:
            entered_date=datetime.strptime(date, "%d-%m-%Y").date()
            today=datetime.now().date()
            if entered_date > today:
                print("INVALID DATE!")
                continue
            break
        except ValueError:
            print("PLEASE ENTER A VALID DATE!")
    transaction_id = max((int(t["id"]) for t in transactions),
                        default=0) + 1
    transaction = {
        "id": transaction_id,
        "date": date,
        "category": list(expense)[selected_category-1],
        "description": description,
        "amount": amount
    }
    transactions.append(transaction)
    with open(file_path, "w", newline="", encoding="utf-8") as file:
        fieldnames = ["id", "date", "category", "description", "amount"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(transactions)
    print("\nTRANSACTION ADDED SUCCESSFULLY!")


def view_expense():
    selected_category=category_list()
    if selected_category == 1:
        print(f"EXPENSE FOR FOOD: ₹{expense['Food']}")
    elif selected_category == 2:
        print(f"EXPENSE FOR TRANSPORTATION: ₹{expense['Transportation']}")
    elif selected_category == 3:
        print(f"EXPENSE FOR SHOPPING: ₹{expense['Shopping']}")
    elif selected_category == 4:
        print(f"EXPENSE FOR RENT: ₹{expense['Rent']}")
    elif selected_category == 5:
        print(f"EXPENSE FOR HEALTH: ₹{expense['Health']}")
    elif selected_category == 6:
       print(f"EXPENSE FOR UTILITIES: ₹{expense['Utilities']}")
    elif selected_category == 7:
        print(f"EXPENSE FOR MISCELLANEOUS: ₹{expense['Miscellaneous']}")

def total_expense():
    total = 0
    for value in expense.values():
        total += value
    print(f"TOTAL EXPENSE: ₹{total}")

def category_list():
    categories= ["1.FOOD","2.TRANSPORTATION","3.SHOPPING",
        "4.RENT","5.HEALTH","6.UTILITIES","7.MISCELLANEOUS"]
    for category in categories:
        print (category)
    print()
    while True:
        selected_category = input("SELECT CATEGORY: ")
        if not selected_category.isdigit():
            print("INVALID SELECTION!")
            continue
        elif int(selected_category)>7 or int(selected_category)<1:
            print("INVALID SELECTION!")
            continue
        else:
            selected_category = int(selected_category)
            return selected_category

def category_summary():
    print("\nCATEGORY SUMMARY: ")
    print(f"1.FOOD : ₹{expense['Food']}\n2.TRANSPORTATION : ₹{expense['Transportation']}\n"
          f"3.SHOPPING :₹{expense['Shopping']}\n4.RENT :₹{expense['Rent']}"
          f"\n5.HEALTH :₹{expense['Health']}\n6.UTILITIES :₹{expense['Utilities']}"
          f"\n7.MISCELLANEOUS :₹{expense['Miscellaneous']}"
            )

def load_transactions():
    if not os.path.exists(file_path):
        return

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            transaction = {
                "id": int(row["id"]),
                "date": row["date"],
                "category": row["category"],
                "description": row["description"],
                "amount": float(row["amount"])
            }

            transactions.append(transaction)

            expense[transaction["category"]] += transaction["amount"]


def transaction_history():
    if not transactions:
        print("\nNO TRANSACTIONS FOUND!")
        return

    print("\n" + "=" * 85)
    print("TRANSACTION HISTORY".center(85))
    print("=" * 85)

    print(f"{'ID':<6}{'DATE':<15}{'CATEGORY':<20}{'DESCRIPTION':<25}{'AMOUNT':>12}")
    print("-" * 85)

    for transaction in transactions:
        print(
            f"{transaction['id']:<6}"
            f"{transaction['date']:<15}"
            f"{transaction['category']:<20}"
            f"{transaction['description']:<25}"
            f"{transaction['amount']:>12.2f}"
        )

    print("=" * 85)

def main():
    print("-------WELCOME TO EXPENSE TRACKER-------")
    while True:
        print("\n"
            "1.ADD EXPENSE\n"
            "2.VIEW EXPENSE\n"
            "3.CALCULATE TOTAL EXPENSE\n"
            "4.CATEGORY SUMMARY\n"
            "5.TRANSACTION HISTORY\n"
            "6.EXIT"
        )
        main_opt= input("ENTER THE OPTION: ")
        if not main_opt.isdigit():
            print("INVALID SELECTION!")
            continue
        elif int(main_opt)>6 or int(main_opt)<1:
            print("INVALID SELECTION!")
            continue
        else:
            main_opt = int(main_opt)
            if main_opt == 1:
                add_expense()
            elif main_opt == 2:
                view_expense()
            elif main_opt == 3:
                total_expense()
            elif main_opt == 4:
                category_summary()
            elif main_opt == 5:
                transaction_history()
            else :
                break
        run = input("\nPRESS 'Y' TO CONTINUE OR ANY OTHER KEY TO EXIT: ").lower()
        if run == "y":
            continue
        else :
            break

if __name__ == "__main__":
    load_transactions()
    main()
    print("!!!THANK YOU FOR USING EXPENSE TRACKER!!!")