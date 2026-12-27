import csv
import os
import math
import smtplib
import ssl
from datetime import datetime
from collections import defaultdict
from email.message import EmailMessage

FILENAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "finances.csv"
)

SENDER_EMAIL = os.environ.get(
    "GMAIL_SENDER_EMAIL",
    "saikrishnakampalli3@gmail.com"
)
RECEIVER_EMAIL = os.environ.get(
    "GMAIL_RECEIVER_EMAIL",
    "mb6363855034@gmail.com"
)
APP_PASSWORD = os.environ.get("GMAIL_APP_PASSWORD", "apeu derd rldd znqf")


# Initialize CSV File
def init_file():
    if not os.path.exists(FILENAME) or os.path.getsize(FILENAME) == 0:
        with open(FILENAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Date", "Type", "Category", "Description", "Amount"
            ])


# Read Transactions
def read_transactions():
    init_file()
    transactions = []

    with open(FILENAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                amount = float(row["Amount"])

                if not math.isfinite(amount) or amount <= 0:
                    continue

                if row["Type"] not in ("Earning", "Expense"):
                    continue

                transactions.append({
                    "Date": row["Date"],
                    "Type": row["Type"],
                    "Category": row["Category"],
                    "Description": row["Description"],
                    "Amount": amount
                })

            except (ValueError, TypeError, KeyError):
                continue

    return transactions


# Send Email
def send_email(subject, body, attachment=False):
    password = APP_PASSWORD.replace(" ", "")

    if not password:
        print("Gmail App Password is not configured.")
        return False

    try:
        msg = EmailMessage()
        msg["From"] = SENDER_EMAIL
        msg["To"] = RECEIVER_EMAIL
        msg["Subject"] = subject
        msg.set_content(body)

        if attachment:
            with open(FILENAME, "rb") as file:
                msg.add_attachment(
                    file.read(),
                    maintype="text",
                    subtype="csv",
                    filename=FILENAME
                )

    except OSError as error:
        print(f"File error: {error}")
        return False

    context = ssl.create_default_context()

    # Try Port 465
    try:
        print("Connecting to Gmail using port 465...")

        with smtplib.SMTP_SSL(
            "smtp.gmail.com",
            465,
            timeout=30,
            context=context
        ) as server:

            server.login(SENDER_EMAIL, password)
            server.send_message(msg)

        print("Email sent successfully!")
        return True

    except smtplib.SMTPAuthenticationError:
        print("Authentication failed. Check your Gmail App Password.")
        return False

    except (OSError, smtplib.SMTPException) as error:
        print(f"Port 465 failed: {error}")
        print("Trying port 587...")

    # Try Port 587
    try:
        with smtplib.SMTP(
            "smtp.gmail.com", 587, timeout=30
        ) as server:

            server.ehlo()
            server.starttls(context=context)
            server.ehlo()

            server.login(SENDER_EMAIL, password)
            server.send_message(msg)

        print("Email sent successfully!")
        return True

    except smtplib.SMTPAuthenticationError:
        print("Authentication failed. Check your Gmail App Password.")
        return False

    except (OSError, smtplib.SMTPException) as error:
        print(f"Email failed: {error}")
        return False


# Add Earning or Expense
def add_transaction(tx_type):
    date_input = input(
        "Date (YYYY-MM-DD, Enter for today): "
    ).strip()

    if date_input:
        try:
            date = datetime.strptime(
                date_input, "%Y-%m-%d"
            ).strftime("%Y-%m-%d")

        except ValueError:
            print("Invalid date.")
            return
    else:
        date = datetime.now().strftime("%Y-%m-%d")

    label = "Source" if tx_type == "Earning" else "Category"

    category = input(f"{label}: ").strip().title()

    if not category:
        print("Category cannot be empty.")
        return

    description = input("Description: ").strip()

    try:
        amount = float(input("Amount: ").strip())

        if not math.isfinite(amount) or amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Invalid amount.")
        return

    amount = round(amount, 2)

    if amount <= 0:
        print("Amount must be at least 0.01.")
        return

    with open(FILENAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            date,
            tx_type,
            category,
            description,
            f"{amount:.2f}"
        ])

    print(f"{tx_type} added successfully!")


# View All Transactions
def view_transactions():
    transactions = read_transactions()

    if not transactions:
        print("No transactions found.")
        return

    earnings = 0
    expenses = 0

    print("\nAll Transactions")
    print("-" * 90)

    print(
        f"{'No':<4} {'Date':<12} {'Type':<10} "
        f"{'Category':<15} {'Description':<25} {'Amount':>12}"
    )

    print("-" * 90)

    for index, tx in enumerate(transactions, 1):
        amount = tx["Amount"]

        if tx["Type"] == "Earning":
            earnings += amount
            sign = "+"
        else:
            expenses += amount
            sign = "-"

        print(
            f"{index:<4} "
            f"{tx['Date']:<12} "
            f"{tx['Type']:<10} "
            f"{tx['Category']:<15.15} "
            f"{tx['Description']:<25.25} "
            f"{sign}{amount:>11.2f}"
        )

    print("-" * 90)
    print(f"Total Earnings: Rs. {earnings:.2f}")
    print(f"Total Expenses: Rs. {expenses:.2f}")
    print(f"Remaining Balance: Rs. {earnings - expenses:.2f}")


# Delete Transaction
def delete_transaction():
    transactions = read_transactions()

    if not transactions:
        print("No transactions to delete.")
        return

    view_transactions()

    try:
        choice = int(input(
            "Enter transaction number (0 to cancel): "
        ))

        if choice == 0:
            print("Deletion cancelled.")
            return

        if not 1 <= choice <= len(transactions):
            print("Invalid transaction number.")
            return

    except ValueError:
        print("Invalid input.")
        return

    removed = transactions.pop(choice - 1)

    with open(FILENAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Date", "Type", "Category", "Description", "Amount"
        ])

        for tx in transactions:
            writer.writerow([
                tx["Date"],
                tx["Type"],
                tx["Category"],
                tx["Description"],
                f"{tx['Amount']:.2f}"
            ])

    print(
        f"Deleted: {removed['Description']} "
        f"- Rs. {removed['Amount']:.2f}"
    )


# Calculate Financial Summary
def calculate_summary():
    transactions = read_transactions()

    earnings = 0
    expenses = 0
    categories = defaultdict(float)

    for tx in transactions:
        amount = tx["Amount"]

        if tx["Type"] == "Earning":
            earnings += amount
        else:
            expenses += amount
            categories[tx["Category"]] += amount

    return earnings, expenses, categories


# Display Financial Summary
def show_summary():
    earnings, expenses, categories = calculate_summary()

    if earnings == 0 and expenses == 0:
        print("No transactions found.")
        return

    print("\nFinancial Summary")
    print("-" * 35)
    print(f"Total Earnings : Rs. {earnings:.2f}")
    print(f"Total Expenses : Rs. {expenses:.2f}")
    print(f"Net Balance    : Rs. {earnings - expenses:.2f}")

    if expenses > 0:
        print("\nSpending Breakdown")

        for category, amount in sorted(
            categories.items(),
            key=lambda item: item[1],
            reverse=True
        ):
            percentage = amount / expenses * 100

            print(
                f"{category:<15}: Rs. {amount:.2f} "
                f"({percentage:.1f}%)"
            )


# Email Financial Report
def email_financial_report():
    earnings, expenses, categories = calculate_summary()

    body = (
        "Finance Management Report\n"
        "=========================\n\n"
        f"Date: {datetime.now().strftime('%Y-%m-%d')}\n\n"
        f"Total Earnings: Rs. {earnings:.2f}\n"
        f"Total Expenses: Rs. {expenses:.2f}\n"
        f"Net Balance: Rs. {earnings - expenses:.2f}\n\n"
        "Spending Breakdown:\n"
    )

    if categories:
        for category, amount in sorted(categories.items()):
            body += f"{category}: Rs. {amount:.2f}\n"
    else:
        body += "No expenses recorded.\n"

    send_email(
        "Finance Management Report",
        body,
        attachment=True
    )


# Main Menu
def main():
    init_file()

    while True:
        print("\n===== FINANCE MANAGEMENT SYSTEM =====")
        print("1. Add Earning")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Financial Summary")
        print("5. Delete Transaction")
        print("6. Email Financial Report")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_transaction("Earning")

        elif choice == "2":
            add_transaction("Expense")

        elif choice == "3":
            view_transactions()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            delete_transaction()

        elif choice == "6":
            email_financial_report()

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
