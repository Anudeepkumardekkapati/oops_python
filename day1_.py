class student:
    pass

   

    def fun(self,s):
        print("iam in function",s)

    def __init__(self,bn,cs,price):
        # print("aim constrcurot")
        # print(name)
        # print(age)
        
        self.branchname=bn
        self.cuphold=cs
        self.price=price
    
    def display(self):
        print(self.branchname)
        print(self.cuphold)
        print(self.price)
    
    def revenue(self):
        print(self.cuphold*self.price)

    
    

obj1=student("adda",18,100)
# obj1.branchname="anudeep"
# obj1.cuphold=10
# obj1.fun("boom")
obj1.display()
obj1.revenue()
# print(obj1.branchname)
# print(obj1.cuphold)
# print(obj1.price)

# obj2=student()
# obj2.branchname="sandeep"
# obj2.cuphold=5
# print(obj2.branchname)
# print(obj2.cuphold)
