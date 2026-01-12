import pandas as pd
import csv
from datetime import datetime
from data_entry import get_amount, get_category, get_date, get_description
import matplotlib.pyplot as plt


class CSV:
    CSV_FILE = "finance_data.csv"
    COLUMNS = ["date", "amount", "category", "description"]
    FORMAT = "%d-%m-%Y"

    @classmethod
    def initialize_csv(cls):
        try:
            pd.read_csv(cls.CSV_FILE)
        except FileNotFoundError:
            df = pd.DataFrame(columns=cls.COLUMNS)
            df.to_csv(cls.CSV_FILE, index=False)

    @classmethod
    def add_entry(cls, date, amount, category, description):
        new_entry = {
            "date": date,
            "amount": amount,
            "category": category,
            "description": description,
        }
        with open(cls.CSV_FILE, "a", newline="") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=cls.COLUMNS)
            writer.writerow(new_entry)
        print("✅ Transaction added successfully")

    @classmethod
    def get_transactions(cls, start_date, end_date):
        df = pd.read_csv(cls.CSV_FILE)
        df["date"] = pd.to_datetime(df["date"], format=CSV.FORMAT)

        start_date = datetime.strptime(start_date, CSV.FORMAT)
        end_date = datetime.strptime(end_date, CSV.FORMAT)

        mask = (df["date"] >= start_date) & (df["date"] <= end_date)
        filtered_df = df.loc[mask]

        if filtered_df.empty:
            print("❌ No transactions found in the given date range.")
            return filtered_df

        print(
            f"\nTransactions from {start_date.strftime(CSV.FORMAT)} to {end_date.strftime(CSV.FORMAT)}"
        )
        print(
            filtered_df.to_string(
                index=False,
                formatters={"date": lambda x: x.strftime(CSV.FORMAT)},
            )
        )

        # ---- SUMMARY ----
        total_spent = filtered_df["amount"].sum()

        print("\n📊 Summary")
        print(f"Total Spent: ₹{total_spent:.2f}")

        category_summary = (
            filtered_df.groupby("category")["amount"].sum().sort_values(ascending=False)
        )

        print("\nCategory-wise Breakdown:")
        for category, amount in category_summary.items():
            print(f"- {category}: ₹{amount:.2f}")

        return filtered_df


def add_transaction():
    CSV.initialize_csv()
    date = get_date(
        "Enter the date of the transaction (dd-mm-yyyy) or press Enter for today: ",
        allow_default=True,
    )
    amount = get_amount()
    category = get_category()
    description = get_description()
    CSV.add_entry(date, amount, category, description)


def plot_transactions(df):
    if df.empty:
        return

    df.set_index("date", inplace=True)
    daily_expense = df.resample("D")["amount"].sum()

    plt.figure(figsize=(10, 5))
    plt.plot(daily_expense.index, daily_expense.values)
    plt.xlabel("Date")
    plt.ylabel("Amount Spent")
    plt.title("Spending Trend Over Time")
    plt.grid(True)
    plt.show()


def main():
    while True:
        print("\n1. Add a new transaction")
        print("2. View transactions and summary within a date range")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            add_transaction()

        elif choice == "2":
            start_date = get_date("Enter the start date (dd-mm-yyyy): ")
            end_date = get_date("Enter the end date (dd-mm-yyyy): ")
            df = CSV.get_transactions(start_date, end_date)

            if not df.empty and input("Do you want to see a spending plot? (y/n): ").lower() == "y":
                plot_transactions(df)

        elif choice == "3":
            print("👋 Exiting FinanceFlow-Python")
            break

        else:
            print("❌ Invalid choice. Enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
