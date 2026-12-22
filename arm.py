import math
n=int(input("Enter Number = "))
sum=0
x=n
for i in range(1,n+1):
    t=math.floor(n%10)
    sum=sum+(t*t*t)
    n=math.floor(n/10)

    if n==0:
        break

if sum==x:
    print("Armstrong Number.")
else:
    print("Not Armstrong Number.")
    
