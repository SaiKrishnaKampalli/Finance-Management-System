# 💰 Finance Management System

A Python-based Finance Management System designed to track income, manage expenses, calculate balances, and send financial reports via email.

## 📌 Project Overview

This menu-driven application helps users maintain personal financial records using CSV file storage. It provides category-wise expense analysis and email reporting through Gmail SMTP.

## ✨ Key Features

- Add earnings and expenses
- View all transactions
- Calculate total income and expenses
- Calculate remaining balance
- Category-wise spending breakdown
- Expense percentage calculation
- Delete transactions
- Email financial reports with CSV attachments
- Automatic CSV file creation
- Input validation and error handling

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| CSV | Data storage |
| SMTP | Email communication |
| Gmail | Financial report delivery |
| DateTime | Date management |
| Collections | Expense categorization |
| SSL/TLS | Encrypted email communication |

## 📂 Project Structure

```text
Finance-Management-System/
├── finance.py
├── finances.csv
├── README.md
└── .gitignore
```

The `finances.csv` file is automatically created when the program runs.

## ⚙️ Installation and Execution

### Prerequisites

- Python 3.x
- Gmail account for email reporting
- Internet connection for email reporting

### Run the Project

Open the project folder in your terminal and run:

```bash
python finance.py
```

No external Python libraries are required.

## 📧 Email Configuration

1. Enable 2-Step Verification in your Google Account.
2. Generate a new Gmail App Password.
3. Update the sender and receiver email addresses in `finance.py`.
4. Set the `GMAIL_APP_PASSWORD` environment variable.

### Windows PowerShell

```powershell
$env:GMAIL_APP_PASSWORD="YOUR_APP_PASSWORD"
python finance.py
```

### Linux / macOS

```bash
export GMAIL_APP_PASSWORD="YOUR_APP_PASSWORD"
python3 finance.py
```

Never upload your app password or personal financial records to GitHub.

## 🖥️ Main Menu

```text
===== FINANCE MANAGEMENT SYSTEM =====
1. Add Earning
2. Add Expense
3. View Transactions
4. Financial Summary
5. Delete Transaction
6. Email Financial Report
7. Exit
Choose an option (1-7):
```

## 📊 Sample Outputs

### Add Earning

```text
Choose an option (1-7): 1
Date (YYYY-MM-DD, Enter for today):
Source: Salary
Description: Monthly Salary
Amount: 50000
Earning added successfully!
```

### Add Expense

```text
Choose an option (1-7): 2
Date (YYYY-MM-DD, Enter for today):
Category: Food
Description: Lunch
Amount: 500
Expense added successfully!
```

### Financial Summary

```text
Financial Summary
-----------------------------------
Total Earnings : Rs. 50000.00
Total Expenses : Rs. 500.00
Net Balance    : Rs. 49500.00

Spending Breakdown
Food           : Rs. 500.00 (100.0%)
```

### Email Financial Report

```text
Choose an option (1-7): 6
Connecting to Gmail using port 465...
Email sent successfully!
```

## 🧮 Financial Calculations

**Net Balance**

Net Balance = Total Earnings - Total Expenses

**Expense Percentage**

Expense Percentage = (Category Expense / Total Expenses) × 100

## 📁 CSV File Format

| Date | Type | Category | Description | Amount |
|---|---|---|---|---|
| 2026-12-29 | Earning | Salary | Monthly Salary | 50000 |
| 2026-12-29 | Expense | Food | Lunch | 500 |
| 2026-12-29 | Expense | Travel | Bus Ticket | 200 |

## 🚀 Future Enhancements

- Graphical User Interface (GUI)
- User registration and login
- Monthly and yearly reports
- Interactive financial charts
- Budget management
- MySQL database integration
- PDF report generation
- Automatic email scheduling
- Mobile-friendly dashboard

## 🎯 Project Objectives

- Simplify personal financial management.
- Track income and expenses efficiently.
- Analyze spending habits.
- Automate financial reporting.
- Maintain persistent financial records.

## 🔐 Security

- Gmail App Password authentication
- SSL/TLS encrypted communication
- Environment variable-based password configuration
- Input validation

## 📚 Learning Outcomes

- Python programming
- File handling
- CSV operations
- SMTP email integration
- Exception handling
- Data validation
- Financial data analysis
- Modular programming

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

## ⭐ Support

If you find this project useful, consider giving it a star on GitHub.

---

**Finance Management System — Track Income, Manage Expenses, and Monitor Financial Health.**
