import mysql.connector as con
conn=con.connect(host="localhost",user="root",password="",database='student_res')
if conn.is_connected():
    print('connected...')
else:
    print('not connected...')
mycursor=conn.cursor()

while True:
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    ch=int(input("Enter your choice = "))

    if ch==1:
        name=input("Enter name = ") 
        password=input("Enter password = ")
        balance=int(input("Enter balance = "))
        sql="insert into bank(name,password,balance)values(%s,%s,%s)"
        mycursor.execute(sql,(name,password,balance))
        conn.commit()
        print(mycursor.rowcount,"Record inserted...")

    elif ch==2:
        name=input("Enter name = ")
        password=input("Enter password =")
        c_sql="select * from bank where name=%s and password=%s"
        mycursor.execute(c_sql,(name,password))
        myresult=mycursor.fetchone()
        if myresult:
            print("Login successful...")
            print("Your balance : ",myresult[3])
        else:
            print("Login failed...")

        c=int(input("1. Deposite\n2. Withdraw\nEnter your choice = "))
        
        if c==1:
            amount=int(input("Enter amount to deposite = "))
            r = myresult[3]
            if myresult[3] <= 25000:
                r += amount
            # a=myresult[3]+amount
            update_sql="update bank set balance=%s where id=%s"
            mycursor.execute(update_sql,(r,myresult[0]))
            d_sql="insert into bank_transaction (user_id,name,transaction_type,deposite,balance)values(%s,%s,%s,%s,%s)"
            mycursor.execute(d_sql,(myresult[0],myresult[1],"deposit",amount,r))
            conn.commit()
            print(mycursor.rowcount,"Record updated...")

        elif c==2:
            amount=int(input("Enter amount to withdraw = "))
            r = myresult[3]
            if myresult[3] - amount >= 5000:
                r -= amount
            update_sql="update bank set balance=%s where id=%s"
            mycursor.execute(update_sql,(r,myresult[0]))
            w_sql="insert into bank_transaction (user_id,name,transaction_type,withdraw,balance)values(%s,%s,%s,%s,%s)"
            mycursor.execute(w_sql,(myresult[0], myresult[1],"withdraw",amount,r))
            conn.commit()
            print(mycursor.rowcount,"Record updated...")
        else:
            print("Enter right choice...!")

    elif ch==3:
        print("Thank you...!")
        break
