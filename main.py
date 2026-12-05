from models import (
    Account,
    SavingsAccount,
    CurrentAccount,
    InsufficientBalanceError
)

from storage import (
    save_transaction,
    save_account,
    load_accounts
)
from analysis import analyze_data

# Load previously saved accounts
accounts = {}

for row in load_accounts():

    acc_no = int(row["Account"])
    name = row["Name"]
    balance = float(row["Balance"])

    if row["Type"] == "Savings Account":
        accounts[acc_no] = SavingsAccount(
            acc_no, name, balance
        )

    elif row["Type"] == "Current Account":
        accounts[acc_no] = CurrentAccount(
            acc_no, name, balance
        )

print(len(accounts), "saved accounts loaded.")


def create_account():

    try:
        acc = int(input("Enter account number: "))
        name = input("Enter account holder name: ")

        if acc in accounts:
            print("Account already exists!")
            return

        balance = float(input("Enter opening balance: "))

        if balance < 0:
            print("Balance cannot be negative")
            return

        print("1. Savings Account")
        print("2. Current Account")

        choice = int(input("Choose account type: "))

        if choice == 1:
            accounts[acc] = SavingsAccount(acc, name, balance)

        elif choice == 2:
            accounts[acc] = CurrentAccount(acc, name, balance)

        else:
            print("Invalid account type")
            return

        # Save account permanently
        save_account(
            acc,
            name,
            accounts[acc].account_type(),
            accounts[acc].get_balance()
        )

        print("Account created successfully!")

    except ValueError:
        print("Invalid input!")

def deposit_money():

    try:
        acc = int(input("Enter account number: "))

        if acc not in accounts:
            print("Account not found!")
            return

        amount = float(input("Enter deposit amount: "))

        result = accounts[acc].deposit(amount)

        save_transaction(
            acc, accounts[acc].name,
            "Deposit", amount,
            accounts[acc].get_balance()
        )

        # Save updated balance
        save_account(
            acc,
            accounts[acc].name,
            accounts[acc].account_type(),
            accounts[acc].get_balance()
        )

        print(result)

    except ValueError as e:
        print("Error:", e)

def withdraw_money():

    try:
        acc = int(input("Enter account number: "))

        if acc not in accounts:
            print("Account not found!")
            return

        amount = float(input("Enter withdrawal amount: "))

        result = accounts[acc].withdraw(amount)

        save_transaction(
            acc, accounts[acc].name,
            "Withdrawal", amount,
            accounts[acc].get_balance()
        )

        # Save updated balance permanently
        save_account(
            acc,
            accounts[acc].name,
            accounts[acc].account_type(),
            accounts[acc].get_balance()
        )

        print(result)

    except (ValueError, InsufficientBalanceError) as e:
        print("Error:", e)

def check_balance():

    acc = int(input("Enter account number: "))

    if acc in accounts:
        a = accounts[acc]

        print("Name:", a.name)
        print("Account Type:", a.account_type())
        print(f"Balance: Rs. {a.get_balance():.2f}")

    else:
        print("Account not found!")


def display_accounts():

    if not accounts:
        print("No accounts available")
        return

    for acc, obj in accounts.items():
        print(
            acc,
            obj.name,
            obj.account_type(),
            obj.get_balance()
        )


# Main Menu
while True:

    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("==== by coder (zishan zaffar) ====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Display Accounts")
    print("6. Analyze Transactions")
    print("7. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            create_account()

        elif choice == 2:
            deposit_money()

        elif choice == 3:
            withdraw_money()

        elif choice == 4:
            check_balance()

        elif choice == 5:
            display_accounts()

        elif choice == 6:
            analyze_data()

        elif choice == 7:
            print("Thank you for using our bank!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number.")