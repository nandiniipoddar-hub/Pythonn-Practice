from random import randint
class train:
    def __init__(self,trainNo):
        self.trainNo=trainNo

    def booking(self,fro,to):
        print(f"ticket is booked in train no. {self.trainNo} from {fro} to {to}")

    def getstatus(self):
        print(f"train no. {self.trainNo} is running on time.")

    def getprice(self,fro,to):
        print(f"ticket price of train no. {self.trainNo} from {fro} to {to} is {randint(222,1000)}")

t=train(6754)
t.booking("punjab","delhi")
t.getstatus()
t.getprice("punjab","delhi")
              