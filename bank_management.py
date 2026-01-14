

import psycopg2
class DBConnection:
    def __init__(self):
        self.conn = psycopg2.connect(
            database = "bank_db",
            user="postgres",
            password="admin",
            hostname="localhost",
            port_id= "5432"
        )
        self.cur = self.conn.cursor()

class BankAccount():
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def display(self):
        print(f"Account No: {self.acc_no}, Name: {self.name}, Balance: ₹{self.balance}")


class Bank:
    def __init__(self):
        self.accounts = []   

    
    def is_unique_acc(self, acc_no):
        for acc in self.accounts:
            if acc.acc_no == acc_no:
                return False
        return True

    def create_account(self):
        acc_no = int(input("Enter Account Number: "))

        if not self.is_unique_acc(acc_no):
            print("Account number already exists!")
            return

        name = input("Enter Account Holder Name: ")
        balance = float(input("Enter Initial Balance: "))

        account = BankAccount(acc_no, name, balance)
        self.accounts.append(account)
        print("Account created successfully!")

    def deposit(self):
        acc_no = int(input("Enter Your Account Number: "))
        amount = float(input("Enter Deposit Amount: "))

        for acc in self.accounts:
            if acc.acc_no == acc_no:
                acc.balance += amount
                print("Amount deposited successfully")
                print("Current Balance:", acc.balance)
                return
        print("Account not found!")

    def withdraw(self):
        acc_no = int(input("Enter Account Number: "))
        amount = float(input("Enter Withdraw Amount: "))

        for acc in self.accounts:
            if acc.acc_no == acc_no:
                if amount > acc.balance:
                    print("Insufficient balance")
                else:
                    acc.balance -= amount
                    print("Amount withdrawn successfully..")
                    print("Remaining Balance:", acc.balance)
                return
        print("Account not found!")

    def check_balance(self):
        acc_no = int(input("Enter Account Number: "))

        for acc in self.accounts:
            if acc.acc_no == acc_no:
                print("Current Balance:", acc.balance)
                return
        print("Account not found..")

    def view_accounts(self):
        if not self.accounts:
            print("No accounts available...")
            return

        print("\n All Bank Accounts")
        for acc in self.accounts:
            acc.display()

    def sort_by_balance(self):
        self.accounts.sort(key=lambda x: x.balance, reverse=True)
        print("Accounts sorted by balance")


def main():
    bank = Bank()

    while True:
        print("\n Bank Account Management System")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. View All Accounts")
        print("6. Sort Accounts by Balance")
        print("7. Exit")  

        choice = input("Enter your choice: ")

        if choice == "1":
            bank.create_account()
        elif choice == "2":
            bank.deposit()
        elif choice == "3":
            bank.withdraw()
        elif choice == "4":
            bank.check_balance()
        elif choice == "5":
            bank.view_accounts()
        elif choice == "6":
            bank.sort_by_balance()
        elif choice == "7":
            print("Thank you for using Bank System")
            break
        else:
            print("Invalid choice! Try again.")


main()
