a=int(input("enter a number:"))
b=int(input("enter a number:"))

if(b==0):
    
    raise ZeroDivisionError("Hey, you cannot divide by zero")
    
else:
    print(a/b)