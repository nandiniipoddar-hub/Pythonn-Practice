from random import randint
class train:
    def __init__(nandini,trainNo): #we can use any name parameter instead of self parameter but still we prefer self paramater for its reliability
        nandini.trainNo=trainNo

    def booking(nandini,fro,to):
        print(f"ticket is booked in train no. {nandini.trainNo} from {fro} to {to}")

    def getstatus(nandini):
        print(f"train no. {nandini.trainNo} is running on time.")

    def getprice(nandini,fro,to):
        print(f"ticket price of train no. {nandini.trainNo} from {fro} to {to} is {randint(222,1000)}")

t=train(6754)
t.booking("punjab","delhi")
t.getstatus()
t.getprice("punjab","delhi")
              