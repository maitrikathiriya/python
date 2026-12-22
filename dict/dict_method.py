d = {"Name":"Maitrie","Number":[1234,4556,678]}
print(d.keys())
print(d.values())
print(d.items())

d = {"Name":"Maitrie","Number":[1234,4556,678]}
for i in d:
    print(i,d[i])

d = {"Name":"Maitrie","Number":[1234,4556,678]}
for i in d.items():
    print(i[0],i[1])
