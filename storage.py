import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")

TRANSACTION_FILE = os.path.join(DATA_DIR, "transactions.csv")
ACCOUNT_FILE = os.path.join(DATA_DIR, "accounts.csv")

# Save transaction history
def save_transaction(acc_no, name, transaction, amount, balance):

    os.makedirs(DATA_DIR, exist_ok=True)

    file_exists = os.path.exists(TRANSACTION_FILE)

    with open(TRANSACTION_FILE, "a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow([
                "Account", "Name", "Type", "Amount", "Balance"
            ])

        writer.writerow([
            acc_no, name, transaction, amount, balance
        ])


# Save or update account details
def save_account(acc_no, name, account_type, balance):

    os.makedirs(DATA_DIR, exist_ok=True)

    accounts = {}

    if os.path.exists(ACCOUNT_FILE):
        with open(ACCOUNT_FILE, "r", newline="") as f:
            reader = csv.DictReader(f)

            for row in reader:
                accounts[row["Account"]] = row

    accounts[str(acc_no)] = {
        "Account": str(acc_no),
        "Name": name,
        "Type": account_type,
        "Balance": str(balance)
    }

    with open(ACCOUNT_FILE, "w", newline="") as f:
        fields = ["Account", "Name", "Type", "Balance"]

        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(accounts.values())


# Load saved accounts
def load_accounts():

    if not os.path.exists(ACCOUNT_FILE):
        return []

    with open(ACCOUNT_FILE, "r", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def read_transactions():

    if not os.path.exists(TRANSACTION_FILE):
        return None

    return TRANSACTION_FILE