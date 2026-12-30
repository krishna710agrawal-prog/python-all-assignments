#write a program which accepts one number from the user and return its factorial

def factorsum(no):
    sum = 0
    for i in range(1,no):
        if no % i == 0:
            sum = sum + i


    return (f"the usm of factors of {no} is {sum}")


x = int(input("enter the number : "))
print(factorsum(x))
