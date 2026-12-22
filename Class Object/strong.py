# import math
# class first:
#     def __init__(self):
#         self.n=int(input("Enter number : "))
        
#     def logic(self):
#         num=1
#         self.x=[]
#         while num<=self.n:
#             t=num
#             sum=0
#             while t!=0:
#                 r=math.floor(t%10)
#                 fact=1
#                 i=1
#                 while i<=r:
#                     fact=fact*i
#                     i+=1
#                 sum+=fact
#                 t=math.floor(t/10)
               
#             if sum==num:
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
        self.num=1
        self.x=[]
        while self.num<=self.n:
            self.t=self.num
            sum=0
            while self.t>0:
                r=math.floor(self.t%10)
                fact=1
                i=1
                while i<=r:
                    fact=fact*i
                    i+=1
                sum+=fact
                self.t=math.floor(self.t/10)
               
            if sum==self.num:
                self.x="This number is Strong number."
            else:
                self.x="This number is Not Strong number."
            self.num+=1

    def display(self):
            print(self.x)
f=first()
f.logic()
f.display()