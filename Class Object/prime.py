# class first:
#     def __init__(self):
#         self.n=int(input("Enter number : "))

#     def logic(self):
#         self.x=[]
#         for i in range(1,self.n):
#             cnt=0
#             for j in range(1,i+1):
#                 if i%j==0:
#                     cnt+=1
#             if cnt<=2:
#                 self.x+=[i]
                
#     def display(self):
#         print(self.x)
# f=first()
# f.logic()
# f.display()

class first:
    def __init__(self):
        self.n=int(input("Enter number : "))

    def logic(self):
        self.x=[]
        for i in range(1,self.n):
            cnt=0
            for j in range(1,i+1):
                if i%j==0:
                    cnt+=1
            if cnt<=2:
                self.x="This number is Prime number."
            else:
                self.x="This number is Not Prime number."
                
    def display(self):
        print(self.x)
f=first()
f.logic()
f.display()