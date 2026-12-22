# import math
# class first:
#     def __init__(self):
#         self.n=int(input("Enter number : "))
        
#     def logic(self):
#         self.x=[]
#         num=10
#         while num<=self.n:
#             t=num
#             rev=0
#             while t!=0:
#                 a=math.floor(t%10)
#                 rev=rev*10+a
#                 t=math.floor(t/10)
#             if rev==num:
#                 self.x+=[num]
#             num+=1

#     def display(self):
#         for i in self.x:
#             print(i)
# f=first()
# f.logic()
# f.display()

import math
class first:
    def __init__(self):
        self.n=int(input("Enter number : "))
        
    def logic(self):
        self.x=[]
        num=10
        while num<=self.n:
            t=num
            rev=0
            while t!=0:
                a=math.floor(t%10)
                rev=rev*10+a
                t=math.floor(t/10)
            if rev==num:
                self.x="This number is Palindrome number."
            else:
                self.x="This number is Not Palindrome number."
            num+=1

    def display(self):
            print(self.x)
f=first()
f.logic()
f.display()