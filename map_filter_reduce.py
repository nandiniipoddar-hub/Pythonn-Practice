from functools import reduce
#map example
l=[1,2,3,4,5,6]
sqaure= lambda x: x*x
sqauredlist= list(map(sqaure,l))
print(sqauredlist)

#filter example

def even(n):
    if (n%2 ==0):
        return True
    return False
onlyeven=filter(even,l)
print(list(onlyeven))

#reduce example

def sum(a,b):
    return a+b

print(reduce(sum,l))
