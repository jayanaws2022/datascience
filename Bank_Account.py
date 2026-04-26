import os
import pickle
from datetime import datetime

DATA_FILE = "bank_data_master.pkl"


class BankSystem:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file
        self.accounts = self.load_data()

    def load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "rb") as file:
                    data = pickle.load(file)
                    if isinstance(data, dict):
                        return data
            except Exception:
                pass
        return {}

    def save_data(self):
        with open(self.data_file, "wb") as file:
            pickle.dump(self.accounts, file)

    def open_account(self, account_number, name, phone, initial_balance=0.0):
        #account_number = random.randint(10**9, 10**10 - 1)
        if account_number in self.accounts:
            print("Account already exists.")
            return

        if initial_balance < 0:
            print("Initial balance cannot be negative.")
            return

        self.accounts[account_number] = {
            "name": name,
            "phone": phone,
            "balance": initial_balance,
            "transactions": []
        }

        if initial_balance > 0:
            self.accounts[account_number]["transactions"].append({
                "type": "open",
                "amount": initial_balance,
                "balance": initial_balance,
                "date": datetime.now().strftime("%Y-%m-%d"),
                "time": datetime.now().strftime("%H:%M:%S")
            })

        self.save_data()
        print("Account created successfully.")
        print(f"Account Number is: ", account_number )
       # print(f"Account Balance: ", self.accounts )
        

    def deposit_amount(self, account_number, amount):
        account = self.accounts.get(account_number)

        if not account:
            print("Account not found.")
            return

        if amount <= 0:
            print("Invalid amount.")
            return

        account["balance"] += amount
        account["transactions"].append({
            "type": "deposit",
            "amount": amount,
            "balance": account["balance"],
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M:%S")
        })

        self.save_data()
        print("Deposit successful.")
        self.display_account(account_number)

    def withdraw_amount(self, account_number, amount):
        account = self.accounts.get(account_number)

        if not account:
            print("Account not found.")
            return

        if amount <= 0:
            print("Invalid withdrawal amount.")
            return

        if amount > account["balance"]:
            print("Insufficient balance.")
            return

        account["balance"] -= amount
        account["transactions"].append({
            "type": "withdraw",
            "amount": amount,
            "balance": account["balance"],
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M:%S")
        })

        self.save_data()
        print("Withdrawal successful.")
        self.display_account(account_number)

    def display_account(self, account_number):
        account = self.accounts.get(account_number)

        if not account:
            print("Account not found.")
            return

        print("\n--- Account Details ---")
        print(f"Account Number : {account_number}")
        print(f"Name           : {account['name']}")
        print(f"Phone          : {account['phone']}")
        print(f"Balance        : {account['balance']:.2f}")

        self.print_transactions(account["transactions"][-5:])

    def list_all_accounts(self):
        if not self.accounts:
            print("No accounts available.")
            return

        print("\n--- All Accounts ---")
        for acc_no, acc in self.accounts.items():
            print(f"{acc_no} - {acc['name']} - {acc['phone']} - Balance: {acc['balance']:.2f}")

    def print_transactions(self, transactions):
        if not transactions:
            print("No transactions yet.")
            return

        print("Transactions:")
        for txn in transactions:
            print(
                f" - Date: {txn['date']} {txn['time']} | "
                f"Type: {txn['type']} | "
                f"Amount: {txn['amount']:.2f} | "
                f"Balance: {txn['balance']:.2f}"
            )

    def filter_transactions_by_type(self, account_number, txn_type):
        account = self.accounts.get(account_number)

        if not account:
            print("Account not found.")
            return

        filtered = [
            txn for txn in account["transactions"]
            if txn["type"].lower() == txn_type.lower()
        ]

        print(f"\n--- Transactions filtered by type: {txn_type} ---")
        self.print_transactions(filtered)

    def filter_transactions_by_date(self, account_number, txn_date):
        account = self.accounts.get(account_number)

        if not account:
            print("Account not found.")
            return

        filtered = [
            txn for txn in account["transactions"]
            if txn["date"] == txn_date
        ]

        print(f"\n--- Transactions on date: {txn_date} ---")
        self.print_transactions(filtered)

    def filter_transactions_by_date_range(self, account_number, from_date, to_date):
        account = self.accounts.get(account_number)

        if not account:
            print("Account not found.")
            return

        try:
            from_dt = datetime.strptime(from_date, "%Y-%m-%d").date()
            to_dt = datetime.strptime(to_date, "%Y-%m-%d").date()
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")
            return

        filtered = []
        for txn in account["transactions"]:
            try:
                txn_dt = datetime.strptime(txn["date"], "%Y-%m-%d").date()
                if from_dt <= txn_dt <= to_dt:
                    filtered.append(txn)
            except ValueError:
                continue

        print(f"\n--- Transactions from {from_date} to {to_date} ---")
        self.print_transactions(filtered)
