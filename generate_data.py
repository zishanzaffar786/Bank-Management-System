import csv
import random
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_FILE = os.path.join(DATA_DIR, "sample_transactions.csv")

names = ["Zishan", "Rahul", "Aman", "Priya", "Neha"]

os.makedirs(DATA_DIR, exist_ok=True)

with open(OUTPUT_FILE, "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Account",
        "Name",
        "Type",
        "Amount",
        "Balance"
    ])

    for i in range(100):

        account = 1001 + (i % 10)
        name = random.choice(names)

        transaction = random.choice(
            ["Deposit", "Withdrawal"]
        )

        amount = random.randint(500, 10000)
        balance = random.randint(1000, 50000)

        writer.writerow([
            account,
            name,
            transaction,
            amount,
            balance
        ])

print("100 sample records generated successfully!")
print("File:", OUTPUT_FILE)
