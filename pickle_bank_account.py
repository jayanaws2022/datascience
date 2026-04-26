import pickle
import os
from datetime import datetime

DATA_FILE = "bank_data.pkl"

def load_accounts():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "rb") as f:
            accounts = pickle.load(f) 
###################I would like to add a logic here to check wheter any data exists in the pickle file############################           

            return accounts
    return {}

def save_accounts(accounts):
    with open(DATA_FILE, "wb") as f:
        pickle.dump(accounts, f)

class BankAccount:
    def __init__(self, account_number, holder_name, balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance
        self.transactions = []
        if balance > 0:
            self.transactions.append((datetime.now(), "Initial Deposit", balance))

    def deposit(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
            self.transactions.append((datetime.now(), "Deposit", amount))
            print(f"Deposited {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance = self.balance - amount
                self.transactions.append((datetime.now(), "Withdraw", amount))
                print(f"Withdrew {amount}. New balance: {self.balance}")
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")

    def display(self):
        print(f"\nAccount {self.account_number} | Holder: {self.holder_name} | Balance: {self.balance}")
        print("Transaction History:")
        if not self.transactions:
            print("  No transactions yet.")
        else:
            for date, t_type, amount in self.transactions:
                print(f"  {date.strftime('%Y-%m-%d %H:%M:%S')} - {t_type}: {amount}")


def main():
    accounts = load_accounts()
    print("Welcome to Toy Bank!")

    while True:
        print("\nMain Menu:")
        print("1. Open Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Display Account")
        print("5. List All Accounts")
        print("6. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            acc_num = input("Enter new account number: ")
            if acc_num in accounts:
                print("Account already exists.")
            else:
                name = input("Enter account holder name: ")
                try:
                    initial_balance = float(input("Enter initial deposit amount: "))
                except ValueError:
                    initial_balance = 0
                    print("Invalid amount entered. Account created with balance 0.")
                accounts[acc_num] = BankAccount(acc_num, name, initial_balance)
                print("Account created successfully.")

        elif choice == "2":
            acc_num = input("Enter account number: ")
            if acc_num in accounts:
                amount = float(input("Enter deposit amount: "))
                accounts[acc_num].deposit(amount)
            else:
                print("Account not found.")

        elif choice == "3":
            acc_num = input("Enter account number: ")
            if acc_num in accounts:
                amount = float(input("Enter withdrawal amount: "))
                accounts[acc_num].withdraw(amount)
            else:
                print("Account not found.")

        elif choice == "4":
            acc_num = input("Enter account number: ")
            if acc_num in accounts:
                accounts[acc_num].display()
            else:
                print("Account not found.")

        elif choice == "5":
            if accounts:
                print("\nAll Accounts:")
                for acc in accounts.values():
                    acc.display()
            else:
                print("No accounts available.")

        elif choice == "6" or choice.lower() == "quit":
            save_accounts(accounts)
            print("Data saved. Have nice DAY!")
            break

        else:
            print("Invalid option. Try again.")



main()
