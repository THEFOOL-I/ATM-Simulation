import csv
import os
FILE = "transactions.csv"
class ATMAccount:
    bank_name = "Simple Bank"

    def __init__(self, account_number, name, pin, balance):
        self.account_number = account_number
        self.name = name
        self.__pin = pin
        self.__balance = balance

    def check_pin(self, pin):
        return self.__pin == pin

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

    def change_pin(self, old_pin, new_pin):
        if self.__pin == old_pin:
            self.__pin = new_pin
            return True
        return False


def save_transaction(account_number, transaction, amount):
    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([account_number, transaction, amount])


def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Account Number", "Transaction", "Amount"])

            writer.writerow(["1001", "Deposit", 5000])
            writer.writerow(["1002", "Deposit", 8000])


def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than 0.")
            else:
                return amount

        except ValueError:
            print("Please enter a valid amount.")


def get_pin():
    while True:
        try:
            pin = int(input("Enter 4-digit PIN: "))

            if pin >= 1000 and pin <= 9999:
                return pin
            else:
                print("PIN must contain 4 digits.")

        except ValueError:
            print("Please enter a valid PIN.")


def view_transactions(account_number):
    try:
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            next(reader)

            found = False

            print("\n----- Transaction History -----")

            for row in reader:
                if row[0] == account_number:
                    print(row[1], ":", "₹", row[2])
                    found = True

            if not found:
                print("No transactions found.")

    except FileNotFoundError:
        print("Transaction file not found.")


create_file()


accounts = {
    "1001": ATMAccount("1001", "Aman", 1234, 10000),
    "1002": ATMAccount("1002", "Riya", 5678, 15000)
}

transaction_types = {"Deposit", "Withdraw"}

menu = (
    "1. Check Balance",
    "2. Deposit Money",
    "3. Withdraw Money",
    "4. Change PIN",
    "5. View Transactions",
    "6. Exit"
)

account_numbers = ["1001", "1002"]


while True:

    print("\n===== ATM SIMULATION =====")
    print("Bank:", ATMAccount.bank_name)
    print("1. Login")
    print("2. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 1:

            account_number = input("Enter account number: ")

            if account_number not in account_numbers:
                print("Account not found.")
                continue

            account = accounts[account_number]

            pin = get_pin()

            if not account.check_pin(pin):
                print("Incorrect PIN.")
                continue

            print("\nWelcome,", account.name)

            while True:

                print("\n----- ATM MENU -----")

                for item in menu:
                    print(item)

                try:
                    option = int(input("Enter choice: "))

                    if option == 1:
                        print("Current Balance: ₹", account.get_balance())

                    elif option == 2:
                        amount = get_amount()

                        if account.deposit(amount):
                            save_transaction(
                                account.account_number,
                                "Deposit",
                                amount
                            )
                            print("Money deposited successfully.")
                            print("New Balance: ₹", account.get_balance())
                        else:
                            print("Invalid amount.")

                    elif option == 3:
                        amount = get_amount()

                        if account.withdraw(amount):
                            save_transaction(
                                account.account_number,
                                "Withdraw",
                                amount
                            )
                            print("Money withdrawn successfully.")
                            print("New Balance: ₹", account.get_balance())
                        else:
                            print("Insufficient balance or invalid amount.")

                    elif option == 4:
                        old_pin = get_pin()
                        new_pin = get_pin()

                        if account.change_pin(old_pin, new_pin):
                            print("PIN changed successfully.")
                        else:
                            print("Incorrect old PIN.")

                    elif option == 5:
                        view_transactions(account.account_number)

                    elif option == 6:
                        print("Logged out.")
                        break

                    else:
                        print("Invalid choice. Please enter 1 to 6.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == 2:
            print("Thank you for using the ATM.")
            break

        else:
            print("Invalid choice. Please enter 1 or 2.")

    except ValueError:
        print("Please enter a valid number.")