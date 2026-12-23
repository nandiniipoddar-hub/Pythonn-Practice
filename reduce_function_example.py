from functools import reduce
l=[1,75,78,65,67985,87,80,400]

def greater(a,b):
    if a>b:
        return a
    return b

print(reduce(greater,l))