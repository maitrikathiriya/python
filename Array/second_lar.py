l = [40,50,10,30,20]
n = len(l)
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]>l[j]:
            t=l[i]
            l[i]=l[j]
            l[j]=t
print(l)

for i in range(n-1):
    if i==n-2:
        print("Second Largest Number = ",l[i])
