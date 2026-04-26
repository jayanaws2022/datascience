from Bank_Account import BankSystem
import random

class NotAllowException(Exception):
    """Raised when the phone number is invalid"""
    pass

def run_bank_app():
    bank = BankSystem()

    while True:
        print("\n===== BANK MENU =====")
        print("1. Open Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Display Account")
        print("5. List All Accounts")
        print("6. Filter Transactions by Type")
        print("7. Filter Transactions by Date")
        print("8. Filter Transactions by Date Range")
        print("Type 'quit' to exit")

        choice = input("Enter your choice: ").strip().lower()

        if choice == "quit":
            print("Exiting program. Data saved.")
            break

        elif choice == "1":
         
            #account_number = input("Enter account number: ").strip()
            try:
                 account_number = random.randint(10**9, 10**10 - 1)
                 name = input("Enter name: ").strip()
                 phone = input("Enter Mobile Number: ").strip()
               

                 if len(phone) != 10 or not phone.isdigit():
                    raise NotAllowException("Invalid option. Please enter 9 digit phone number.")
                
      
            except NotAllowException as ex:
                print("Error:", ex)
                
                continue
                
                


            try:
                initial_balance = float(input("Enter initial balance: ").strip())
                bank.open_account(account_number, name, phone, initial_balance)
            except ValueError:
                print("Invalid balance.")

        elif choice == "2":
            account_number = int(input("Enter account number: ").strip())
            try:
                amount = float(input("Enter deposit amount: ").strip())
                bank.deposit_amount(account_number, amount)
            except ValueError:
                print("Invalid amount.")

        elif choice == "3":
            account_number = int(input("Enter account number: ").strip())
            try:
                amount = float(input("Enter withdrawal amount: ").strip())
                bank.withdraw_amount(account_number, amount)
            except ValueError:
                print("Invalid amount.")

        elif choice == "4":
            account_number = int(input("Enter account number: ").strip())
            bank.display_account(account_number)

        elif choice == "5":
            bank.list_all_accounts()

        elif choice == "6":
            account_number = int(input("Enter account number: ").strip())
            txn_type = input("Enter transaction type (deposit / withdraw / open): ").strip().lower()
            bank.filter_transactions_by_type(account_number, txn_type)

        elif choice == "7":
            account_number = int(input("Enter account number: ").strip())
            txn_date = input("Enter transaction date (YYYY-MM-DD): ").strip()
            bank.filter_transactions_by_date(account_number, txn_date)

        elif choice == "8":
            account_number = int(input("Enter account number: ").strip())
            from_date = input("Enter from date (YYYY-MM-DD): ").strip()
            to_date = input("Enter to date (YYYY-MM-DD): ").strip()
            bank.filter_transactions_by_date_range(account_number, from_date, to_date)

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    run_bank_app()
