# write a program that accepts a number and check whether it is divisible by 3 and 5

A = int(input("enter the number you want to chack :"))

def CheckDivisible(A):
    if (A % 3 == 0 and A % 5 == 0):
        print(A,"is divisible by both 3 and 5")
    else:
        print(A,"is not divisible by both 3 and 5")
    
CheckDivisible(A)



