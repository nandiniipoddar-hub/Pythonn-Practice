class calculator:
    def __init__(self,n):
        self.n=n
    def square(self):
        print(f"the square of {self.n} is {self.n**2}")

    def cube(self):
        print(f"the cube of {self.n} is {self.n**3}")

    def squareroot(self):
        print(f"the square root of {self.n} is {self.n**0.5}")

    @staticmethod #staticmethod doesn't require self ..
    def hello():
        print("hello there")

a=calculator(4)
a.hello()
a.square()
a.cube()
a.squareroot()