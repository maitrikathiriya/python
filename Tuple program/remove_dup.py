"""t = (1,2,1,3,2,1,4,3)
l=list(t)
n=len(l)
for i in range(n):
    j = i + 1
    while j < n:
        if l[i] == l[j]:
            for k in range(j,n-1):
                l[k] = l [k+1]
            n-=1
        j+=1
t = tuple(l)
for i in range(n):
    print(t[i],end="  ")"""

l = [1,2,1,3,2,1,4,3]
n=len(l)
for i in range(n):
    for j in range(i+1,n-1):
        if l[i] == l[j]:
            for k in range(j,n-1):
                l[k] = l[k+1]
            n-=1
for i in range(n-1):
    print(l[i])
