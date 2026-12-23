class employee:
    a=1

    @classmethod  #class method is used to access class atttribute even after creting changes in instance attribute
    
    def show(cls):
        print(f"the value of a is {cls.a}")

e=employee()
e.a=45
e.show()