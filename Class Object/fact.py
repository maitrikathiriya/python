class first:
    def __init__(self):
        self.n=int(input("Enter number : "))

    def logic(self):
        self.fact=1
        self.x=[]

        for i in range(1,self.n+1):
            self.fact*=i
            self.x+=[self.fact]

    def display(self):
        for i in self.x:
            print(i)
f=first()
f.logic()
f.display()