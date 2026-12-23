def divisible5(n):
    if n%5==0:
        return True
    return False

a=[1,75,78,65,67985,87,80,400]
f=list(filter(divisible5,a))
print(f)