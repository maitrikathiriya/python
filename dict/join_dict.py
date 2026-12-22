d = {"Name":"Maitrie","Number":3245546,"Course":"python",'Fees':50000}
d2 = {'education':'BSC.IT','result':'pass'}
d.update(d2)
print(d)

d1={"Name":"Maitrie"}
d2={'education':'BSC.IT'}
d3={'result':'pass'}
d = {**d1,**d2,**d3}
print(d)

d1 = {"Name":"Maitrie",'Number':3245546}
d2 = {'education':'BSC.IT','result':'pass'}
d1.update(d2)
print(d1)