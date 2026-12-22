d = {"Name":"Maitrie","Number":3245546,"Course":" Development"}
# using pop('key')
d.pop('Name')
print(d)
d.update({'Fees':12234})
print(d)
# using popitem(),it removes last inserted item
d.popitem()
print(d)
del d['Number']
print(d)
d.clear()
print(d)
del d
print(d)