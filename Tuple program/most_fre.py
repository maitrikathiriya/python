t = (1,2,3,4,5,2,3,1,6)
print(t)
cnt=0

for i in t:
    x=0
    for j in t:
        if i==j:
            x+=1
    if x>cnt:
        cnt=x
        f=i
print("Fre : ",f)
        
