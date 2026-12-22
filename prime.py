n=int(input("Enter Number = "))
cnt=0
for i in range(1,n):
    if n%i==0:
        cnt+=1

if cnt<=2:
    print("Prime Number.")
else:
    print("Not Prime Number.")
