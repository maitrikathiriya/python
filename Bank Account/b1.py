from datetime import datetime

class Bank:

    def __init__(self):
        self.passw = "mk123"
        self.transactions = []

        print("1.SAVING ACCOUNT")
        print("2.CURRENT ACCOUNT")

        choice = int(input("Enter your choice : "))

        if choice == 1:
            self.balance = 20000
        elif choice == 2:
            self.balance = 30000
        else:
            print("Invalid Choice")
            exit()

        self.display_balance()
        self.login()

    def display_balance(self):
        print(f"Current Balance : ₹{self.balance}")

    def login(self):
        cnt = 1
        while cnt <= 3:
            password = input("Enter Password : ")
            if password == self.passw:
                print("YOUR ACCOUNT IS OPEN SUCCESSFULLY...!")
                return
            else:
                cnt += 1
                if cnt <= 3:
                    print("WRONG PASSWORD...")
                else:
                    print("EXIT")
                    exit()

    def withdraw(self):
        password = input("Enter Password : ")

        if password == self.passw:
            amount = int(input("Enter Withdraw Amount : "))

            if self.balance - amount >= 5000:
                self.balance -= amount

                dt = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                self.transactions.append(f"Withdraw ₹{amount} Balance ₹{self.balance}{dt}")
                print("WITHDRAW SUCCESSFUL.")
                self.display_balance()
            else:
                print("Minimum Balance ₹5000 Required")
        else:
            print("Wrong Password")

    def deposit(self):
        password = input("Enter Password : ")

        if password == self.passw:
            amount = int(input("Enter Deposit Amount : "))

            if amount <= 25000:
                self.balance += amount

                dt = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                self.transactions.append(
                    f"Deposit ₹{amount} Balance ₹{self.balance} {dt}"
                )

                print("DEPOSIT SUCCESSFUL")
                self.display_balance()

            else:
                print("Maximum Deposit Limit ₹25000")
        else:
            print("Wrong Password")

    def check_balance(self):
        self.display_balance()

    def change_password(self):
        old = input("Enter Old Password : ")

        if old == self.passw:
            new = input("Enter New Password : ")
            confirm = input("Confirm New Password : ")

            if new == confirm:
                self.passw = new
                print("Password Changed Successfully")
            else:
                print("Password Does Not Match")
        else:
            print("Wrong Password")

    def print_passbook(self):
        if not self.transactions:
            print("No Transactions Found")
        else:
            print("\n----- PASSBOOK -----")
            for t in self.transactions:
                print(t)

        self.display_balance()

    def menu(self):
        while True:
            print("1. Withdraw")
            print("2. Deposit")
            print("3. Check Balance")
            print("4. Change Password")
            print("5. Print Passbook")
            print("6. Exit")

            choice = input("Enter Your Choice : ")

            if choice == "1":
                self.withdraw()

            elif choice == "2":
                self.deposit()

            elif choice == "3":
                self.check_balance()

            elif choice == "4":
                self.change_password()

            elif choice == "5":
                self.print_passbook()

            elif choice == "6":
                print("Thank You...")
                break
            else:
                print("Invalid Choice")
obj = Bank()
obj.menu()