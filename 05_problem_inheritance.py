class vector:
    def __init__(self,i,j,k):
        self.i=i
        self.j=j
        self.k=k

    def __add__(self,v2):
        result = vector(self.i+v2.i,self.j+v2.j,self.k+v2.k)
        return result

    def __mul__(self,v2):
        result = self.i*v2.i+self.j*v2.j+self.k*v2.k
        return result

    def __str__(self):
        return f"vector({self.i}i + {self.j}j + {self.k}k)"

a = vector(1,2,3)
b = vector(4,5,6)
c = vector(7,8,9)
print(a+b)
print(a*b)
print(a*c)
print(b+c)
