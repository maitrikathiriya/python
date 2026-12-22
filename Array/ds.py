l = [40,50,10,30,20]

for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]<l[j]:
            t=l[i]
            l[i]=l[j]
            l[j]=t

print(l)
