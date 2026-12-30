# write a program which accepts a number from user and check whether is prime or not

def checkprime(no):
    if no <= 1:
        return ("not prime") 
    count = 0
    for i in range(1,no+1):
        if no % i == 0:
            count = count + 1

    if count > 2:
        return("not prime")
    else:
        return("prime")
    

x = int(input("enter the number : "))
print(checkprime(x))