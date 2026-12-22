t = (40,50,10,30,20)
l=list(t)
n = len(l)
l.sort()
print(l)
t=tuple(l)
for i in range(n-1):
    if i==n-2:
        print("Second Largest Number = ",t[i])
