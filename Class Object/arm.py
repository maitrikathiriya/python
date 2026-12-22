# import math
# class first:
#     def __init__(self):
#         self.n=int(input("Enter number : "))
        
#     def logic(self):
#         self.x=[]
#         self.num=1
#         while self.num<=self.n:
#             t=self.num
#             sum=0
#             while t!=0:
#                 a=math.floor(t%10)
#                 sum=sum+(a*a*a)
#                 t=math.floor(t/10)
#             if sum==self.num:
#                 self.x+=[self.num]
#             self.num+=1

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
        self.x=self.n
        
    def logic(self):
        self.r=0
        b=0
        self.y=0
        while self.n>0:
            t=math.floor(self.n%10)
            b+=1
            self.n=math.floor(self.n/10)
        self.a=self.x

        while self.x>0:
            z=math.floor(self.x%10)
            self.r=self.r+math.pow(z,b)
            self.x=math.floor(self.x/10)
            
        if self.r==self.a:
            self.y="This number is armstrong number."
        else:
            self.y="This number is Not armstrong number."

    def display(self):
            print(self.y)
f=first()
f.logic()
f.display()