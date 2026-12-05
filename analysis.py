import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from storage import read_transactions
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def recursive_sum(numbers):

    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


def analyze_data():

    try:
        file = read_transactions()

        if file is None:
            print("No transaction data found!")
            return

        df = pd.read_csv(file)

        if df.empty:
            print("Transaction file is empty!")
            return

        df.drop_duplicates(inplace=True)
        df.dropna(inplace=True)

        if df.empty:
            print("No valid transaction records!")
            return

        deposits = df[df["Type"] == "Deposit"]
        withdrawals = df[df["Type"] == "Withdrawal"]

        grouped = df.groupby("Type")["Amount"].sum()

        amounts = np.array(df["Amount"])

        print("\nTransaction Summary:")
        print(grouped)

        print("Average:", np.mean(amounts))
        print("Maximum:", np.max(amounts))
        print("Minimum:", np.min(amounts))
        print("Standard Deviation:", np.std(amounts))

        print("Total Deposits:",
              recursive_sum(deposits["Amount"].tolist()))

        print("Total Withdrawals:",
              recursive_sum(withdrawals["Amount"].tolist()))

        print("Total Transactions:", len(df))

        print("Net Transaction Amount:",
              deposits["Amount"].sum() -
              withdrawals["Amount"].sum())

        # Bar chart
        grouped.plot(kind="bar", title="Transaction Summary")
        plt.ylabel("Amount")
        plt.tight_layout()
        plt.savefig(os.path.join(BASE_DIR, "transaction_bar.png"))
        plt.show()
        plt.close()

        # Pie chart
        grouped.plot(kind="pie", autopct="%1.1f%%",
                     title="Transaction Distribution")
        plt.ylabel("")
        plt.tight_layout()
        plt.savefig(os.path.join(BASE_DIR, "transaction_pie.png"))
        plt.show()
        plt.close()

        # Histogram
        plt.hist(amounts, bins=10)
        plt.title("Transaction Amount Distribution")
        plt.xlabel("Amount")
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.savefig(os.path.join(BASE_DIR, "transaction_histogram.png"))
        plt.show()
        plt.close()

        # Save insights
        with open(os.path.join(BASE_DIR, "insights.txt"), "w") as f:
            f.write("BANKING ANALYSIS REPORT\n")
            f.write(str(grouped))
            f.write("\nAverage Transaction: ")
            f.write(str(np.mean(amounts)))

        print("Analysis completed!")

    except (ValueError, KeyError, OSError) as e:
        print("Analysis error:", e)

def analyze_sample_data():

    file = os.path.join(BASE_DIR, "data", "sample_transactions.csv")

    df = pd.read_csv(file)

    print("\n===== SAMPLE DATA ANALYSIS =====")

    grouped = df.groupby("Type")["Amount"].sum()

    amounts = np.array(df["Amount"])

    print("\nTransaction Summary:")
    print(grouped)

    print("\nTotal Records:", len(df))
    print("Average:", np.mean(amounts))
    print("Maximum:", np.max(amounts))
    print("Minimum:", np.min(amounts))
    print("Standard Deviation:", np.std(amounts))

    print("Total Deposits:",
          df[df["Type"] == "Deposit"]["Amount"].sum())

    print("Total Withdrawals:",
          df[df["Type"] == "Withdrawal"]["Amount"].sum())

    # Sample bar chart
    grouped.plot(kind="bar", title="Sample Transaction Summary")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.savefig(os.path.join(BASE_DIR, "sample_transaction_bar.png"))
    plt.close()

    # Sample pie chart
    grouped.plot(kind="pie", autopct="%1.1f%%",
                 title="Sample Transaction Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(os.path.join(BASE_DIR, "sample_transaction_pie.png"))
    plt.close()

    # Sample histogram
    plt.hist(amounts, bins=10)
    plt.title("Sample Transaction Amount Distribution")
    plt.xlabel("Amount")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(os.path.join(BASE_DIR, "sample_transaction_histogram.png"))
    plt.close()
    # Save sample insights
    with open(os.path.join(BASE_DIR, "sample_insights.txt"), "w") as f:

        f.write("BANK MANAGEMENT SYSTEM - SAMPLE ANALYSIS\n\n")

        f.write("Total Records: " + str(len(df)) + "\n")
        f.write("Total Deposits: " + str(df[df["Type"] == "Deposit"]["Amount"].sum()) + "\n")
        f.write("Total Withdrawals: " + str(df[df["Type"] == "Withdrawal"]["Amount"].sum()) + "\n")
        f.write("Average Transaction: " + str(np.mean(amounts)) + "\n")
        f.write("Maximum Transaction: " + str(np.max(amounts)) + "\n")
        f.write("Minimum Transaction: " + str(np.min(amounts)) + "\n")

    print("Sample insights saved!")
    print("\nSample analysis completed!")
        