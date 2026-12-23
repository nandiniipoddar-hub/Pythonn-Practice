class programmer:
    company="microsoft"
    def __init__(self,name,salary,pin):
        self.name=name
        self.salary=salary
        self.pin=pin

p1=programmer("nandini",500000,141120)
p2=programmer("anshika",600000,141120)
p3=programmer("kunal",1000000,141120)
print(p1.name,p1.salary,p1.pin,p1.company)
print(p2.name,p2.salary,p2.pin,p2.company)
print(p3.name,p3.salary,p3.pin,p3.company)