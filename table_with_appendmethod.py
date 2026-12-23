n=int(input("Enter a number for multiplication table: "))
multiplication_table=[n*i for i in range(1,11)]
with open("multiplication_table.txt","a") as f:
    f.write(str(multiplication_table) + "\n")