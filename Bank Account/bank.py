from datetime import datetime

print("1.SAVING ACCOUNT")
print("2.CURRENT ACCOUNT")

n = int(input("Enter your choice : "))

if n == 1:
    a = 20000
    print(a)
elif n == 2:
    a = 30000
    print(a)
else:
    print("Invalid Choice.")
    exit()

passw = input("Create password : ")

transactions = []

cnt = 1
while cnt <= 3:
    password = input("Enter password : ")

    if passw == password:
        print("YOUR ACCOUNT IS OPEN SUCCESSFULLY..!")
        break
    else:
        cnt += 1
        if cnt <= 3:
            print("WRONG PASSWORD...")
        else:
            print("EXIT")
            exit()
while True:

    print("1. Withdraw")
    print("2. Deposit")
    print("3. Check Balance")
    print("4. Change Password")
    print("5. Print Passbook")
    print("6. Exit")

    n1 = input("Enter your choice : ")

    if n1 == "1":
        password = input("Enter password : ")

        if password == passw:
            wid = int(input("Enter withdraw amount : "))

            if a - wid >= 5000:
                a -= wid

                dt = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                transactions.append(f"Withdraw  ₹{wid}  Balance: ₹{a}  {dt}")
                print("WITHDRAW SUCCESSFUL.")
                print("Balance =", a)
            else:
                print("Minimum balance ₹5000 required.")
        else:
            print("Wrong Password.")


    elif n1 == "2":
        password = input("Enter password : ")

        if password == passw:
            dep = int(input("Enter deposit amount : "))

            if dep <= 25000:
                a += dep
                dt = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                transactions.append(f"Deposit  ₹{dep}  Balance: ₹{a}  {dt}")
                print("DEPOSIT SUCCESSFUL.")
                print("Balance =", a)
            else:
                print("Maximum deposit limit is ₹25000")
        else:
            print("Wrong Password.")

    elif n1 == "3":
        print("Current Balance =", a)

    elif n1 == "4":
        password = input("Enter old password : ")

        if password == passw:
            passw = input("Enter new password : ")
            pp=input("Confirm new password : ")
            if passw == pp:
                print("Password changed successfully.")
            else:
                print("Password does not match.")
        else:
            print("Wrong Password.")


    elif n1 == "5":
        if len(transactions) == 0:
            print("No Transactions Found.")
        else:
            for t in transactions:
                print(t)
        print("Current Balance :", a)


    elif n1 == "6":
        print("Thank You...!")
        break
    else:
        print("Invalid Choice.")