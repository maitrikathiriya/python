l = [10,20,40,50]
n=30
p=3
l = l+[0]
for i in range(len(l)-1,p-1,-1):
    l[i] = l[i-1]
l[p-1] = n
print(l)
