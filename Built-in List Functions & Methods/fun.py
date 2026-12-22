x = abs(3+5j)
print(x)

a=[1,5,3,9]
b=[1,4,6,3,7]
print(max(a))
print(min(b))

print(bin(10))

x = 10
y = 10
print(bool(x == y))
z = 'Creative Design'
print(bool(z))

s=sum([1,2])
print(s)
s = sum([1, 2, 2], 10)
print(s)

s = sum([1 + 2j, 3 + 4j])
print(s)
s = sum([1 + 2j, 3 + 4j], 2 + 2j)
print(s)
s = sum([1 + 2j, 2, 1.5 - 2j])
print(s) 

print(float(8))
print(float(7.19)) 
print(float("-24.17"))
print(float(" -17.15\n")) 

# integer
print(format(123, "d"))
# float arguments
print(format(123.4567898, "f"))
# binary format
print(format(12, "b")) 

print(pow(4, 2)) 
print(pow(-4, 2)) 
print(pow(4, -2))
print(pow(-4, -2))

x = 4
y = 7
z = 3
print(pow(x, y, z)) 

a=2+3-4+(5*6)
print(a)

x=divmod(10, 3)
print(x)

x = ord("h")
print(x)

t = (3,6,8,2,5,8,10)
print(sorted(t,))