class employee:
    a=1

class programmer(employee):
    b=2

class programmermanager(programmer):
    c=3

o=programmermanager()
print(o.a,o.b,o.c)