d = {"Name":"Maitrie","Number":[1234,4556,678]}
d['Fees']=35000
d.update({"Job":"yes"})
print(d)

d = {"Name":"Maitrie","Number":[1234,4556,678],"Course":"Development"}
d.update({"Weight": 30, "Height": 5})
print(d)

d = {"Name":"Maitrie","Number":[1234,4556,678],"Course":"Development"}
d.update([("Weight", 30), ("Height", 5)])
print(d)

d = {"Name":"Maitrie","Number":3245546,"Course":"Development"}
d.update([("Weight", 30), ("Height", 5)])
d.update({'State':'Raj'})
for i,j in d.items():
    print(i,":",j)
