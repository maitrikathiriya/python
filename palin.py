import math
n=int(input("Enter Number = "))
r=0
p=n
for i in range(1,n+1):
    t=math.floor(n%10)
    r=r*10+t
    n=math.floor(n/10)

    if n==0:
        break
if p==r:
    print("Palindrome Number.")
else:
    print("Not Palindrome Number.")
