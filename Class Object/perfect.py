# class first:
#     def __init__(self):
#         self.n=int(input("Enter number : "))
        
#     def logic(self):
#         num=1
#         self.x=[]
#         while num<=self.n:
#             t=num
#             sum=0
#             i=1
#             while i<t:
#                 if t%i==0:
#                     sum+=i
#                 i+=1
#             if sum==num:
#                 self.x+=[num]
#             num+=1

#     def display(self):
#         for i in self.x:
#             print(i)
# f=first()
# f.logic()
# f.display()


class first:
    def __init__(self):
        self.n=int(input("Enter number : "))
        
    def logic(self):
        self.num=1
        self.x=[]
        while self.num<=self.n:
            self.t=self.num
            sum=0
            i=1
            while i<self.t:
                if self.t%i==0:
                    sum+=i
                i+=1
            if sum==self.num:
                self.x="This number is Perfect number."
            else:
                self.x="This number is Not Perfect number."
            self.num+=1

    def display(self):
        print(self.x)
f=first()
f.logic()
f.display()