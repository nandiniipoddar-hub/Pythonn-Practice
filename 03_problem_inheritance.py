class employee:
    salary = 234
    increment = 10

    @property
    def salaryafterincrement(self):
        return self.salary + (self.salary * self.increment /100)

    @salaryafterincrement.setter
    def salaryafterincrement(self, salary):
        self.increment = ((salary-self.salary)/self.salary)*100

e = employee()
print(e.salaryafterincrement)
e.salaryafterincrement = 280
print(e.increment)
