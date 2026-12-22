class first:
    def __init__(self):
        self.n=int(input("Enter number : "))

    def logic(self):
        a=0
        b=1
        self.x=[]
        while(a<self.n):
            self.x+=[a]
            c=a+b
            a=b
            b=c
            
    def display(self):
        for i in self.x:
            print(i)
f=first()
f.logic()
f.display()