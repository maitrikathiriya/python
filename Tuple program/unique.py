t = (1,2,3,4,5,2,3,1,6)
n=int(input("Enter Number : "))
cnt=0

for i in t:
    if i==n:
        cnt+=1
if cnt==1:
    print("Unique Number...")
else:
    print("Not Unique Number...")
