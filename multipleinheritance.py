class employee:
    company="ITC"
    name = "nandini"
    def show(self):
        print(f" my name is {self.name} and Im working in {self.company} company.")

class coder:
    language="python"
    def printlanguage(self):
        print(f" this coder knows every language but his fav. language is {self.language}")

class programmer(employee,coder):

    def showcompany(self):
        print(f" he is also working in {self.company} company and his prgramming language is {self.language} ")

a=employee()
b=programmer()
c=coder()

a.show()
b.showcompany()
c.printlanguage()