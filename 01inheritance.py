class employee:
    company="ITC"
    name = "nandini"
    def show(self):
        print(f" my name is {self.name} and Im working in {self.company} company.")

class programmer(employee):

    def showcompany(self):
        print(f"he is also working in {self.company} company. ")

a=employee()
b=programmer()

a.show()
b.showcompany()
               