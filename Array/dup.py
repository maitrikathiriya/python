l = [1,2,3,2,4,1,5]
n = len(l)
for i in range(n):
    for j in range(i+1,n):
        if l[i] == l[j]:
            print(l[j])
