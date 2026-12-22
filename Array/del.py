l = [10,20,30,40,50]
d=20
j=0
for i in range(len(l)):
    if d==l[i]:
        for j in range(i,len(l)-1):
            l[j] = l[j+1]
for i in range(len(l)-1):
    print(l[i])


